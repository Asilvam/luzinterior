#!/usr/bin/env python3
"""Recover only the omitted directory into a private, lossless TAR supplement."""

from __future__ import annotations

import base64
import ftplib
import getpass
import hashlib
import json
import os
import ssl
import sys
import tarfile
import tempfile
import uuid
import warnings
from datetime import datetime, timezone
from pathlib import Path

HOST = "s500.v2nets.com"
USER = "luzinter"
PORT = 21
ROOT = Path(__file__).resolve().parents[2]
BACKUP = ROOT / "backups" / "20261120-144155"
PRIMARY = BACKUP / "luzinterior-original-20261120-144155.tar.gz"
PRIMARY_SHA256 = "4f92a50443082415b6ac83529b498ca514bd4bb9711a0d76664fc3113b451b53"
MAX_BYTES = 20 * 1024 * 1024
MAX_FILES = 500
MAX_DEPTH = 10


class VerifiedFTPS(ftplib.FTP_TLS):
    """Use the verified control TLS session for protected passive transfers."""

    def ntransfercmd(self, cmd, rest=None):
        connection, size = ftplib.FTP.ntransfercmd(self, cmd, rest)
        if not self._prot_p:
            connection.close()
            raise RuntimeError("Se rechazó un canal de datos sin TLS.")
        try:
            connection = self.context.wrap_socket(
                connection,
                server_hostname=self.host,
                session=self.sock.session,
            )
        except Exception:
            connection.close()
            raise
        return connection, size


def sha256(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def wire_bytes(name: str) -> bytes:
    # The post-login FTP codec is Latin-1 solely as a reversible byte mapping.
    return name.encode("latin-1", errors="strict")


def safe_component(name: str) -> None:
    raw = wire_bytes(name)
    if not raw or name in {".", ".."} or b"/" in raw:
        raise RuntimeError("Componente de ruta no permitido.")
    if any(value < 32 or value == 127 for value in raw):
        raise RuntimeError("Nombre con caracteres de control; no se enviará por FTP.")


def tar_name(remote: str) -> str:
    return wire_bytes(remote).decode("utf-8", errors="surrogateescape")


def describe(remote: str) -> dict:
    raw = wire_bytes(remote)
    return {
        "path_bytes_base64": base64.b64encode(raw).decode("ascii"),
        "path_escaped": ascii(raw.decode("utf-8", errors="surrogateescape")),
    }


def metadata(remote: str, facts: dict, directory: bool) -> tarfile.TarInfo:
    info = tarfile.TarInfo(tar_name(remote))
    info.type = tarfile.DIRTYPE if directory else tarfile.REGTYPE
    info.mode = int(facts.get("unix.mode", "0755" if directory else "0644"), 8)
    modified = facts.get("modify", "").split(".")[0]
    info.mtime = (
        int(datetime.strptime(modified, "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc).timestamp())
        if modified
        else 0
    )
    return info


def main() -> None:
    if not sys.stdin.isatty():
        raise RuntimeError("Ejecuta esta utilidad directamente en Terminal; no uses pipes.")
    if not BACKUP.is_dir() or not PRIMARY.is_file():
        raise RuntimeError("No se encontró el respaldo previo en su ubicación aprobada.")
    if sha256(PRIMARY) != PRIMARY_SHA256:
        raise RuntimeError("El respaldo previo no coincide con su SHA-256. No se continuará.")

    with tarfile.open(PRIMARY, "r:gz", encoding="utf-8", errors="surrogateescape") as archive:
        existing_roots = {
            item.name.split("/", 1)[0].encode("utf-8", errors="surrogateescape")
            for item in archive
        }

    connection = VerifiedFTPS(context=ssl.create_default_context(), timeout=20)
    connection.trust_server_pasv_ipv4_address = False
    try:
        connection.connect(HOST, PORT)
        connection.auth()
        print(f"Certificado verificado: {HOST}:{PORT}; {connection.sock.version()}.")
        print("Solo se recuperará la carpeta omitida; no se modificarán archivos remotos.")
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass(f"Contraseña FTP de {USER} (oculta): ")
        try:
            connection.login(USER, password)
        finally:
            password = ""
        connection.prot_p()
        connection.encoding = "latin-1"
        connection.cwd("public_html")

        candidates = []
        for name, facts in connection.mlsd(facts=["type", "size", "modify", "unix.mode"]):
            raw = wire_bytes(name)
            if (
                facts.get("type") == "dir"
                and raw.startswith(b"Oraci")
                and b"n de Sanaci" in raw
                and raw.endswith(b"_archivos")
                and raw not in existing_roots
            ):
                safe_component(name)
                candidates.append((name, facts))
        if len(candidates) != 1:
            raise RuntimeError(
                f"Se esperaban 1 carpeta inequívoca y se encontraron {len(candidates)}. No se descargará."
            )

        selected, selected_facts = candidates[0]
        print("Carpeta identificada por sus bytes; generando suplemento privado.")
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        stem = f"luzinterior-supplement-ftps-{stamp}-{uuid.uuid4().hex[:8]}"
        temporary = BACKUP / f"{stem}.partial.tar.gz"
        final = BACKUP / f"{stem}.tar.gz"
        records = []
        total_bytes = 0
        file_count = 0
        seen = set()

        with temporary.open("xb") as output:
            os.chmod(temporary, 0o600)
            with tarfile.open(
                fileobj=output,
                mode="w:gz",
                format=tarfile.GNU_FORMAT,
                encoding="utf-8",
                errors="surrogateescape",
            ) as supplement:

                def visit(remote: str, facts: dict, depth: int) -> None:
                    nonlocal total_bytes, file_count
                    if depth > MAX_DEPTH or remote in seen:
                        raise RuntimeError("Profundidad o repetición de rutas no permitida.")
                    seen.add(remote)
                    kind = facts.get("type")
                    if kind == "dir":
                        supplement.addfile(metadata(remote, facts, True))
                        records.append({**describe(remote), "type": "directory"})
                        children = list(connection.mlsd(remote, facts=["type", "size", "modify", "unix.mode"]))
                        if len(children) > MAX_FILES:
                            raise RuntimeError("La carpeta excede el alcance previsto.")
                        for child, child_facts in children:
                            if child_facts.get("type") in {"cdir", "pdir"}:
                                continue
                            safe_component(child)
                            visit(f"{remote}/{child}", child_facts, depth + 1)
                    elif kind == "file":
                        file_count += 1
                        announced_size = int(facts.get("size", "-1"))
                        if file_count > MAX_FILES or announced_size < 0 or total_bytes + announced_size > MAX_BYTES:
                            raise RuntimeError("El volumen excede el alcance selectivo previsto.")
                        downloaded = 0
                        digest = hashlib.sha256()
                        with tempfile.TemporaryFile(dir=BACKUP) as content:

                            def receive(block: bytes) -> None:
                                nonlocal downloaded
                                downloaded += len(block)
                                if total_bytes + downloaded > MAX_BYTES:
                                    raise RuntimeError("La transferencia excedió el límite previsto.")
                                digest.update(block)
                                content.write(block)

                            connection.retrbinary(f"RETR {remote}", receive)
                            if downloaded != announced_size:
                                raise RuntimeError("El tamaño cambió durante la lectura; no se declarará completo.")
                            after_size = connection.size(remote)
                            if after_size != announced_size:
                                raise RuntimeError("El archivo remoto cambió durante la transferencia.")
                            content.seek(0)
                            info = metadata(remote, facts, False)
                            info.size = downloaded
                            supplement.addfile(info, content)
                        total_bytes += downloaded
                        records.append({**describe(remote), "type": "file", "size_bytes": downloaded, "sha256": digest.hexdigest()})
                    else:
                        raise RuntimeError("Se encontró un enlace o tipo especial; no se seguirá.")

                visit(selected, selected_facts, 0)

        # Publish only this new local artifact; never overwrite a prior backup.
        os.link(temporary, final)
        temporary.unlink()
        os.chmod(final, 0o400)
        archive_hash = sha256(final)
        receipt = {
            "status": "downloaded_not_extracted",
            "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "host": HOST,
            "port": PORT,
            "method": "explicit FTPS; verified TLS for control and data",
            "remote_parent": "/home/luzinter/public_html",
            "selected_directory": describe(selected),
            "archive": final.name,
            "archive_bytes": final.stat().st_size,
            "sha256": archive_hash,
            "file_count": file_count,
            "file_bytes": total_bytes,
            "original_bytes_names_preserved": True,
            "source_unmodified": True,
            "entries": records,
        }
        receipt_path = BACKUP / f"{stem}.json"
        with receipt_path.open("x", encoding="ascii") as output:
            os.chmod(receipt_path, 0o600)
            json.dump(receipt, output, ensure_ascii=True, indent=2)
            output.write("\n")
        with (BACKUP / "SHA256SUMS").open("a", encoding="ascii") as output:
            output.write(f"{archive_hash}  {final.name}\n")
        print(f"Suplemento preservado: {final}")
        print(f"Archivos: {file_count}; bytes: {total_bytes}")
        print(f"SHA-256: {archive_hash}")
        print(f"Recibo: {receipt_path}")
        print("No se extrajo nada en original/. Avisa en el chat para continuar la verificación.")
    finally:
        connection.close()


if __name__ == "__main__":
    try:
        main()
    except (Exception, KeyboardInterrupt) as error:
        print(f"Transferencia detenida ({type(error).__name__}): {error}", file=sys.stderr)
        print("No se cambió la configuración del servidor. Cualquier .partial se conserva como incompleto.", file=sys.stderr)
        sys.exit(1)
