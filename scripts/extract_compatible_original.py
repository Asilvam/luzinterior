#!/usr/bin/env python3
"""Extract the approved macOS reference copy; preserve archived names in a map.

No network, dependencies, content rewriting, database import or code execution.
Run without arguments for a read-only plan; --apply requires the approved scope.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import shutil
import stat
import tarfile
import unicodedata
import uuid
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

ROOT = Path('/Users/alejandrosilvamonsalve/Documents/Develop/luzinterior')
BACKUP = ROOT / 'backups/20261120-144155'
SOURCES = [
    ('luzinterior-original-20261120-144155.tar.gz', 'FILE-INVENTORY.jsonl',
     '4f92a50443082415b6ac83529b498ca514bd4bb9711a0d76664fc3113b451b53'),
    ('luzinterior-supplement-ftps-20261120T191315Z-c8eb97ea.tar.gz',
     'SUPPLEMENT-FILE-INVENTORY.jsonl',
     '50a77434391862dc227c5c399e1db709434c166781e8f467155dc8ac7029e05d'),
]
EXCLUDED = {b'amonra.cl', b'cadenasdeoracion.org', b'fundacionliara.org',
            b'sanacionplaneta.org', b'oraculos.cl', b'www.cadenasdeoracion.org',
            b'www.sanacionplaneta.org'}


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def key(name):
    return unicodedata.normalize('NFD', name).casefold()


def compatible(component):
    try:
        text = component.decode('utf-8')
    except UnicodeDecodeError:
        # A representation choice, not a claim about the historical encoding.
        text = component.decode('latin-1')
    text = unicodedata.normalize('NFC', text)
    if not text or text in {'.', '..'} or any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError('Unsafe component')
    if '/' in text or ':' in text or len(text.encode('utf-8')) > 255:
        raise ValueError('Unplanned macOS-incompatible component')
    return text


def private_json(path, value):
    with path.open('x', encoding='utf-8') as f:
        os.chmod(path, 0o600)
        json.dump(value, f, ensure_ascii=True, indent=2)
        f.write('\n')


def plan():
    records = {}
    children = defaultdict(set)
    for archive, inventory, expected in SOURCES:
        if digest(BACKUP / archive) != expected:
            raise ValueError('Archive SHA-256 mismatch')
        for line in (BACKUP / inventory).read_text().splitlines():
            row = json.loads(line)
            raw = base64.b64decode(row['path_bytes_base64'], validate=True)
            parts = raw.split(b'/')
            if raw in records or any(c in {b'', b'.', b'..'} for c in parts):
                raise ValueError('Duplicate or unsafe source path')
            if parts[0] in EXCLUDED or row['type'] not in {'file', 'directory'}:
                raise ValueError('Out-of-scope source path or special entry')
            records[raw] = {**row, 'source_archive': archive}
            for i, c in enumerate(parts):
                children[tuple(parts[:i])].add(c)
    for raw, row in records.items():
        parts = raw.split(b'/')
        for i in range(1, len(parts)):
            parent = records.get(b'/'.join(parts[:i]))
            if not parent or parent['type'] != 'directory':
                raise ValueError('Missing directory or file used as ancestor')

    components = {}
    renamed = []
    for parent, names in children.items():
        preferred = {n: compatible(n) for n in names}
        reserved = {key(n) for n in preferred.values()}
        used = set()
        for raw in sorted(names, key=lambda n: (preferred[n] != preferred[n].lower(), n)):
            name = preferred[raw]
            if key(name) in used:
                path = PurePosixPath(name)
                suffix = '__case_' + hashlib.sha256(raw).hexdigest()[:12]
                name = path.stem + suffix + path.suffix
                if key(name) in used or key(name) in reserved:
                    raise ValueError('Collision suffix already exists')
                renamed.append(b'/'.join((*parent, raw)))
            used.add(key(name))
            components[(parent, raw)] = name

    mapped = []
    seen = set()
    for raw, row in records.items():
        parts = raw.split(b'/')
        local = '/'.join(components[(tuple(parts[:i]), c)] for i, c in enumerate(parts))
        localkey = key(local)
        if localkey in seen:
            raise ValueError('Normalized destination collision')
        seen.add(localkey)
        mapped.append({**row, 'local_path': local,
                       'path_representation_changed': raw != local.encode('utf-8')})
    return mapped, len(renamed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    os.umask(0o077)
    mapped, collision_count = plan()
    counts = Counter(r['type'] for r in mapped)
    total = sum(r['size_bytes'] for r in mapped if r['type'] == 'file')
    summary = {'entries':len(mapped), 'counts':dict(counts), 'file_bytes':total,
               'changed_paths':sum(r['path_representation_changed'] for r in mapped),
               'collision_components_renamed':collision_count}
    print(json.dumps(summary))
    for row in mapped:
        if row['path_representation_changed']:
            print(json.dumps({k:row[k] for k in ('path_escaped','local_path')},ensure_ascii=True))
    if not args.apply:
        return
    destination = ROOT / 'original'
    if destination.is_symlink() or not destination.is_dir() or any(destination.iterdir()):
        raise ValueError('original/ must be an existing empty real directory')
    if shutil.disk_usage(ROOT).free < total * 2 + 100 * 1024 * 1024:
        raise ValueError('Insufficient disk margin')
    token = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ') + '-' + uuid.uuid4().hex[:8]
    stage = ROOT / ('.original-stage-' + token)
    stage.mkdir(mode=0o700)
    path_map = BACKUP / ('EXTRACTION-PATH-MAP-' + token + '.json')
    private_json(path_map, {
        'status':'planned', 'destination':str(destination),
        'rules':{'invalid_utf8':'Latin-1 byte-to-Unicode mapping; original bytes in base64',
                 'unicode':'NFC', 'case_collision':'keep lowercase when possible; append __case_<SHA256-prefix> to sibling',
                 'local_permissions':'private read-only reference: files 0400; directories 0500',
                 'content':'unchanged; no link rewriting; no code execution'},
        'entries':mapped,
    })
    for row in sorted(mapped,key=lambda r:r['local_path'].count('/')):
        if row['type'] == 'directory':
            (stage / row['local_path']).mkdir(mode=0o700)
    expected_by_archive = defaultdict(dict)
    for row in mapped:
        expected_by_archive[row['source_archive']][row['path_bytes_base64']] = row
    consumed = set()
    for archive, _, _ in SOURCES:
        with tarfile.open(BACKUP / archive,'r:gz',encoding='utf-8',errors='surrogateescape') as tar:
            for member in tar:
                raw = member.name.rstrip('/').encode('utf-8','surrogateescape')
                encoded = base64.b64encode(raw).decode('ascii')
                row = expected_by_archive[archive].get(encoded)
                ident = (archive,encoded)
                if row is None or ident in consumed:
                    raise ValueError('Unexpected or repeated TAR entry')
                consumed.add(ident)
                kind = 'file' if member.isfile() else 'directory' if member.isdir() else 'special'
                if kind != row['type'] or member.size != row['size_bytes']:
                    raise ValueError('TAR metadata disagrees with inventory')
                if member.mtime != row['mtime_epoch'] or format(member.mode,'04o') != row['mode_octal']:
                    raise ValueError('TAR dates or permissions disagree with inventory')
                if kind == 'file':
                    target = stage / row['local_path']
                    with tar.extractfile(member) as source, target.open('xb') as output:
                        shutil.copyfileobj(source,output)
                    if target.stat().st_size != row['size_bytes'] or digest(target) != row['sha256']:
                        raise ValueError('Extracted bytes disagree with inventory')
                    os.utime(target,(member.mtime,member.mtime))
                    os.chmod(target,0o400)
    if len(consumed) != len(mapped):
        raise ValueError('Missing source entries')
    # Independent destination traversal: verify paths, types and every file again.
    actual = {}
    for parent, dirs, files in os.walk(stage,followlinks=False):
        for name in dirs + files:
            path = Path(parent) / name
            mode = path.lstat().st_mode
            if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
                raise ValueError('Unexpected local special entry')
            actual[unicodedata.normalize('NFC',path.relative_to(stage).as_posix())] = path
    if set(actual) != {r['local_path'] for r in mapped}:
        raise ValueError('Destination path set differs from map')
    for row in mapped:
        path = actual[row['local_path']]
        if row['type'] == 'file':
            if not path.is_file() or path.stat().st_size != row['size_bytes'] or digest(path) != row['sha256']:
                raise ValueError('Independent destination verification failed')
        elif not path.is_dir():
            raise ValueError('Destination directory missing')
    for row in sorted(mapped,key=lambda r:r['local_path'].count('/'),reverse=True):
        if row['type'] == 'directory':
            target = stage / row['local_path']
            os.utime(target,(row['mtime_epoch'],row['mtime_epoch']))
            os.chmod(target,0o500)
    for archive, _, expected in SOURCES:
        if digest(BACKUP / archive) != expected:
            raise ValueError('Archive changed during extraction')
    if destination.is_symlink() or any(destination.iterdir()):
        raise ValueError('Destination changed during extraction')
    os.rename(stage,destination)  # Replaces only the checked empty directory.
    os.chmod(destination,0o500)
    report = {
        'status':'verified_compatible_reference_extracted',
        'timestamp_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
        'destination':str(destination), 'path_map':path_map.name,
        'path_map_sha256':digest(path_map), **summary,
        'all_file_hashes_match':True, 'all_paths_and_types_match':True,
        'archives_unchanged':True, 'source_names_preserved_in_map':True,
        'source_mtime_applied':True, 'local_permissions':'files 0400; directories 0500',
        'limitations':['Compatible reference copy, not a byte-identical filename representation.',
                      'Links and historical code were not executed or rewritten.',
                      'Case-disambiguated names may require later link mapping in the approved POC.',
                      'No independent full remote manifest or atomic snapshot guarantee.',
                      'No owner, ACL or extended attribute preservation guarantee.',
                      'Remote temporary archive retained; deletion requires approval.'],
    }
    report_path = BACKUP / ('EXTRACTION-REPORT-' + token + '.json')
    private_json(report_path, report)
    print(json.dumps({'report':str(report_path),'map':str(path_map),'status':report['status']}))


if __name__ == '__main__':
    main()
