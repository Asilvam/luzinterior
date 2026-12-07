# Extracción local compatible con macOS

Estado: ejecutada y verificada el 20 de noviembre de 2026, tras aprobación explícita del usuario. Esta decisión sustituye los estados históricos de extracción pendiente sin eliminarlos. No autoriza auditoría o implementación de la POC.

## Copia de referencia

Destino: /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/original/. Está físicamente fuera de Git. Contiene 18.343 entradas: 16.741 archivos y 1.602 directorios; 317.883.634 bytes lógicos de archivos (aproximadamente 303,16 MiB). Se conservaron todos los archivos, incluso las dos variantes de cada par con igual contenido.

Es una representación compatible de los nombres, no una reproducción exacta de los bytes de nombres del servidor. Los dos TAR y el SQL privados permanecen intactos y son la referencia preservada. No se reescribió contenido, se ejecutó PHP/CGI, se reprodujo multimedia ni se importó SQL.

## Reglas aprobadas y aplicadas

- Cada componente válido UTF-8 se representa en Unicode NFC. Los componentes no UTF-8 se representan mediante el mapeo Latin-1 a Unicode; se conserva el nombre original completo en base64. Esto no certifica la codificación histórica de los documentos.
- Ocho rutas cambian por codificación, incluidas la carpeta recuperada y su hijo.
- Seis pares de nombres que difieren en mayúsculas se preservan sin deduplicar. Se retiene el nombre en minúsculas y se agrega un sufijo determinista a la otra variante, antes de la extensión.
- En total cambian 14 rutas. El resto conserva su representación. No se reescriben enlaces internos; su evaluación corresponde a una auditoría posterior autorizada.
- Archivos 0400 y directorios 0500 para una referencia privada de solo lectura. No se aplican propietarios o permisos ejecutables heredados. Permisos originales y fechas se conservan en el mapa; se aplicaron y comprobaron las fechas de modificación locales. No se garantiza conservación de ACL, propietarios o atributos extendidos.

| Nombre archivado    | Nombre local compatible                |
| ------------------- | -------------------------------------- |
| musica/02.WAV       | musica/02__case_eeb9c56fd27a.WAV       |
| musica/dolenc.WAV   | musica/dolenc__case_55cf7ce89dcd.WAV   |
| musica/enya.WAV     | musica/enya__case_047ada8b8fe0.WAV     |
| musica/adamla.WAV   | musica/adamla__case_a63e0d51448d.WAV   |
| musica/aft.WAV      | musica/aft__case_4a6e5bfd6978.WAV      |
| musica/kykyusak.WAV | musica/kykyusak__case_44feb0a5ecac.WAV |

## Mapa reversible e informe privados

Ambos están en /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/backups/20261120-144155/, fuera de Git:

- EXTRACTION-PATH-MAP-20261120T191831Z-4ae10369.json: todas las entradas, ruta local, bytes originales en base64, archivo fuente, tipo, tamaño, SHA-256 y metadatos. Se creó antes de escribir los archivos; su campo planned indica ese momento. El informe siguiente acredita la ejecución completada.
- EXTRACTION-REPORT-20261120T191831Z-4ae10369.json: resultado, hash del mapa, validaciones, cifras y límites.

No copiar estos manifiestos detallados ni los originales al repositorio: los archivos históricos pueden contener información privada o credenciales heredadas.

## Verificación realizada

Se compararon las entradas TAR con los inventarios previos, sin extraer rutas absolutas, escapes, enlaces o tipos especiales. Se comprobó la ausencia de los siete directorios excluidos. El plan verificó unicidad ante diferencias de mayúsculas y normalización. La extracción se realizó en un directorio temporal local privado y vacío; cada archivo coincidió con el SHA-256 y tamaño del inventario.

Un recorrido independiente de destino confirmó el conjunto exacto de rutas y tipos, y volvió a verificar contenido, tamaños, permisos y fechas de los 16.741 archivos y 1.602 directorios antes del traslado final. Los checksums del TAR inicial, suplemento y SQL coinciden. original/ estaba vacío antes del traslado y no se sobrescribieron archivos.

En el primer intento, el traslado final fue rechazado después de aplicar solo lectura a la raíz temporal. Se verificó nuevamente la copia, se permitió temporalmente escribir en esa raíz para el traslado, y se aplicó 0500 tras moverla a original/. La utilidad scripts/extract_compatible_original.py quedó corregida con ese orden. No se creó una segunda extracción, no quedó un directorio temporal de esta operación y no se modificaron los TAR.

## Límites y siguiente etapa

La fase local del respaldo queda completada bajo la estrategia compatible aprobada. La omisión conocida fue recuperada. No existe un manifiesto remoto completo independiente ni garantía de instantánea atómica del servidor; no se certifica una integridad exhaustiva más allá del alcance documentado. Los enlaces internos y el funcionamiento del sitio no fueron auditados.

El archivo temporal privado remoto /home/luzinter/luzinterior-original-20261120-144155.tar.gz permanece fuera de las raíces web. Su eliminación sigue pendiente de autorización específica y no impide disponer de la copia local. No modificarlo ni eliminarlo automáticamente.

La siguiente etapa recomendada es la auditoría técnica, visual y de contenidos sobre la copia local, con su propia aprobación explícita. No se instalaron Astro o dependencias, se hicieron commits o se alteraron servicios remotos.
