# Resultado del respaldo por cPanel — en curso

## Autorización y alcance

El usuario autorizó proceder por cPanel después de revisar BACKUP-PLAN.md. Se seleccionaron 894 entradas de public_html, excluyendo las siete carpetas aprobadas. Se comprobó inclusión de .htaccess y cadenadeoracion/. No se modificaron ni renombraron archivos originales. No se descargaron otros sitios o buzones.

## Base de datos preservada

Se revisaron solamente nombres de tablas: 54 tablas con prefijo jos_, coherentes con la aplicación Joomla asociada a luzinter_oracion. No se abrieron registros mediante la interfaz. Una descarga inicial de phpMyAdmin no proporcionó un archivo local verificable; se utilizó el enlace de respaldo de esa única base en cPanel, sin respaldar la cuenta completa.

Archivo preservado: ../backups/20261120-144155/luzinter_oracion.sql.gz, relativo a la raíz de luzinterior (fuera de Git). Tamaño gzip: 25.647 bytes. Tamaño SQL descomprimido comprobado en memoria: 118.932 bytes. Se encontraron 54 sentencias CREATE TABLE; todas con prefijo jos_. No se restauró ni ejecutó SQL.

SHA-256: `f59b7a58cdcd1f5beecf8f8f9f314cea54956f9ad9f26559c0973e7e54dee6c8`. Se conservaron el archivo y un SHA256SUMS en la carpeta privada de respaldo. No hay comparación de hash con origen. El SQL puede contener información privada y permanece fuera del repositorio.

## Archivo web parcial en servidor

Se generó directamente en /home/luzinter/luzinterior-original-20261120-144155.tar.gz, fuera de todas las raíces web confirmadas, sin sobrescribir un archivo anterior. cPanel muestra 233,83 MiB y permisos 0644. No se creó una URL pública.

La compresión terminó con fallo: el directorio mostrado como «Oraci�n de Sanaci�n_archivos» no pudo ser localizado por gtar. No se intentó corregirlo mediante renombrado. El archivo es parcial y no representa un respaldo íntegro. La copia de esa carpeta sigue pendiente mediante un mecanismo que preserve su nombre original.

## Transferencia web pendiente

La descarga automática del enlace JavaScript del Administrador de archivos fue rechazada por la política de seguridad del navegador. También se bloqueó el acceso automatizado a la página interna de descargas. No se eludieron esos bloqueos. Se pidió al usuario descargar manualmente el archivo privado desde cPanel y comunicar su ubicación local.

Mientras no exista un archivo local verificable, no es posible generar su SHA-256, validar rutas, extraerlo o producir el inventario web. original/ permanece vacío. La carpeta local privada preparada es /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/backups/20261120-144155.

## Pendientes

1. Recibir y preservar el archivo web parcial descargado manualmente; calcular hash y validar su contenido.
2. Recuperar el directorio omitido sin modificar producción; si cPanel no permite hacerlo, solicitar autorización para evaluar el siguiente método del plan (SFTP/SSH existente o FTPS).
3. Comprobar nombres, codificación y colisiones antes de extraer. No sobrescribir ni recodificar.
4. Generar inventario de los archivos realmente recuperados y registrar faltantes explícitos.
5. Actualizar el resultado final y la documentación cuando haya evidencia local.
6. Limpiar el archivo temporal privado remoto solo mediante autorización específica. No se eliminó ningún archivo.

No se instalaron dependencias, se hicieron commits, se configuraron remotos, se implementó Astro ni se avanzó a la auditoría técnica/visual. El Prompt 3 todavía no está completado.

## Estado actualizado tras la descarga manual — 2026-11-20

Esta sección sustituye el estado pendiente de transferencia descrito arriba, que se conserva como historial. El usuario confirmó que el archivo web estaba en Descargas y se comprobó su presencia local. Se preservó una copia idéntica en:

`/Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/backups/20261120-144155/luzinterior-original-20261120-144155.tar.gz`

- Archivo gzip: 245.192.667 bytes; aproximadamente 233,83 MiB.
- SHA-256: `4f92a50443082415b6ac83529b498ca514bd4bb9711a0d76664fc3113b451b53`.
- Lectura completa del flujo gzip y CRC: correctos.
- Archivo preservado con permisos locales 0400; contenido sin cambios.
- 18.341 entradas: 16.740 archivos y 1.601 directorios.
- 317.781.234 bytes lógicos de archivos.
- Cero rutas absolutas o con segmentos de escape, cero rutas de los siete sitios excluidos, cero rutas duplicadas y cero enlaces simbólicos o duros.

El archivo continúa siendo PARCIAL respecto del origen: cPanel omitió una carpeta por el error de nombre registrado. Que el gzip sea válido no demuestra que la selección de origen esté íntegra.

### Inventario preservado

Se generaron FILE-INVENTORY.jsonl y FILE-INVENTORY.csv junto al respaldo, fuera de Git. Incluyen todas las entradas, tipo, tamaño, fecha de modificación, permisos y SHA-256 de cada archivo. Los nombres se representan mediante escapes y mediante los bytes originales codificados en base64, para no perder información de nombres no UTF-8. ACQUISITION-REPORT.json documenta los resultados y SHA256SUMS registra los hashes del TAR y el SQL. ACQUISITION-STATUS.json conserva el estado previo como historial.

### Impedimentos de extracción

La prevalidación detectó seis rutas que contienen bytes no UTF-8 y seis pares que colisionarían en un volumen que no distingue mayúsculas/minúsculas:

- musica/02.WAV y musica/02.wav.
- musica/dolenc.wav y musica/dolenc.WAV.
- musica/enya.wav y musica/enya.WAV.
- musica/adamla.WAV y musica/adamla.wav.
- musica/aft.WAV y musica/aft.wav.
- musica/kykyusak.WAV y musica/kykyusak.wav.

Los hashes de cada par coinciden. Aun así, no se deduplicó ni se renombró nada, porque se deben conservar ambos nombres.

El montaje de datos del Mac se identifica como APFS. No se pudo consultar su variante concreta con diskutil porque DiskManagement no estuvo disponible; no se afirma haber confirmado la sensibilidad a mayúsculas del volumen. APFS exige nombres válidos UTF-8 para crearlos, según [Apple](https://developer.apple.com/library/archive/documentation/FileManagement/Conceptual/APFS_Guide/FAQ/FAQ.html). Un volumen APFS sensible a mayúsculas resolvería los pares de nombres, pero no por sí solo los seis nombres no UTF-8.

Por ello, original/ permanece vacío. No se creó una imagen de disco, no se montaron volúmenes y no se instalaron utilidades. La extracción fiel queda pendiente de acordar una estrategia; no se convirtió la codificación ni se ejecutaron archivos originales.

### Próximas decisiones propuestas, no ejecutadas

1. Autorizar la evaluación de SFTP/SSH ya existente o FTPS, en el orden del plan, para recuperar la carpeta omitida sin renombrarla en producción. Si se desea permanecer exclusivamente en cPanel, documentar que la copia sigue parcial hasta resolver esa limitación.
2. Acordar una estrategia local: conservar siempre TAR y nombres originales como referencia y, si se aprueba, crear una copia de trabajo con nombres compatibles y un mapa reversible. No aplicarla a original/ sin una autorización explícita que modifique el criterio de preservación. Otra opción es evaluar un entorno local que soporte los nombres originales, justificando previamente cualquier herramienta adicional.
3. La copia temporal /home/luzinter/luzinterior-original-20261120-144155.tar.gz sigue en el servidor, fuera de las raíces web. No se eliminó y su limpieza requiere autorización específica.

El Prompt 3 no está completado: están pendientes la carpeta omitida y la extracción. El respaldo disponible, sus hashes y su inventario sí están preservados y documentados.

## Evaluación posterior de acceso — 2026-11-20

No se encontró una conexión SSH/SFTP existente utilizable; el usuario confirmó que no dispone de una configuración. Sin generar claves ni habilitar servicios, se comprobó como alternativa FTPS explícito con certificado válido y TLS 1.3 en s500.v2nets.com:21. No hubo autenticación ni descarga adicional. Recuperación del directorio omitido mediante FTPS propuesta y pendiente de aprobación; consultar TRANSFER-ACCESS.md. original/ permanece vacío y el TAR previo sigue parcial.

## Recuperación FTPS aprobada y preparada — 2026-11-20

El usuario aprobó la recuperación selectiva por FTPS. Se creó scripts/recover_luzinterior_ftps.py, sin dependencias adicionales, con verificación TLS y contraseña introducida en un prompt local oculto. El control automático de iTerm fue bloqueado por la herramienta; se solicitó al usuario ejecutar el comando en su Terminal. Suplemento pendiente de recepción y verificación. No se modificó producción ni se extrajo en original/. Instrucciones en FTPS-RECOVERY.md.

## Estado vigente: omisión recuperada; extracción pendiente — 2026-11-20

El propietario ejecutó la utilidad FTPS autorizada, introduciendo la contraseña localmente. Se verificaron el recibo y el suplemento, sin acceder a la contraseña ni efectuar nuevos cambios remotos. El TAR inicial sigue siendo parcial por sí solo; el suplemento recupera la omisión conocida y debe conservarse junto a él y al SQL. Esto sustituye los estados históricos de recuperación pendiente.

- Suplemento: luzinterior-supplement-ftps-20261120T191315Z-c8eb97ea.tar.gz; 62.467 bytes comprimidos.
- SHA-256: `50a77434391862dc227c5c399e1db709434c166781e8f467155dc8ac7029e05d`.
- Contiene la carpeta con nombre de bytes Latin-1 que cPanel omitió y únicamente Thumbs.db, de 102.400 bytes. El nombre se muestra como «Oración de Sanación_archivos» al interpretarlo como Latin-1; los bytes archivados no se convirtieron.
- SHA-256 de Thumbs.db: `92e21d21c15661f426655165d80b3c8ec495792b44e4f914cbc9857e97158a8e`.
- gzip/CRC correcto; nombres, tipos, tamaños y hash por archivo coinciden con el recibo; sin rutas inseguras, enlaces o tipos especiales; sin superposición con el TAR previo.
- Los tres archivos de SHA256SUMS coinciden con sus hashes. El TAR inicial y el SQL no fueron modificados.
- Conjunto web: 18.343 entradas, 16.741 archivos, 1.602 directorios y 317.883.634 bytes lógicos.

Se preservaron FTPS-VERIFICATION-REPORT.json y SUPPLEMENT-FILE-INVENTORY.jsonl/.csv en backups/20261120-144155, fuera de Git. Los informes e inventarios previos permanecen intactos y describen el TAR inicial.

### Límites vigentes

La omisión conocida quedó recuperada, pero no hay comparación contra un manifiesto remoto completo ni checksums independientes de origen; no se certifica una instantánea exhaustiva o atómica del servidor. El conjunto tiene ocho rutas no UTF-8 (seis previas y la carpeta recuperada con su hijo) y los seis pares que difieren en mayúsculas ya registrados. original/ se confirmó vacío.

El Prompt 3 continúa pendiente de la estrategia de extracción y su ejecución aprobada. Se propone conservar los TAR como referencia inmutable y evaluar una copia local compatible con nombres UTF-8 y un mapa reversible; cualquier cambio de representación o estructura requiere aprobación antes de implementarse. No se creó esa copia, no se montaron volúmenes ni se instalaron herramientas. El temporal privado remoto permanece sin eliminar; requiere autorización específica. No se avanzó a auditoría o POC.

## Resultado vigente: fase local del respaldo completada — 2026-11-20

El usuario aprobó expresamente la copia compatible y el mapa reversible. Se extrajeron ambos TAR a original/, anteriormente vacío, con 16.741 archivos y 1.602 directorios (317.883.634 bytes lógicos). Cada archivo coincide en tamaño y SHA-256 con su inventario. El recorrido independiente comprobó rutas, tipos, fechas y permisos; los tres checksums de respaldos siguen coincidiendo. No se alteró contenido ni se deduplicó.

Se adaptaron ocho rutas por codificación y seis por diferencias de mayúsculas, conservando la correspondencia exacta de bytes originales en el mapa privado. Archivos 0400 y directorios 0500; metadatos originales en el mapa. Detalles y limitaciones en EXTRACTION.md. Este resultado sustituye los estados históricos de extracción pendiente.

Mapa: backups/20261120-144155/EXTRACTION-PATH-MAP-20261120T191831Z-4ae10369.json, relativo a la raíz del proyecto; informe EXTRACTION-REPORT-20261120T191831Z-4ae10369.json en la misma carpeta. Ambos fuera de Git. El mapa constituye además el inventario completo de correspondencias de la copia compatible.

La fase local solicitada del Prompt 3 está completada con la representación aprobada: respaldo preservado, checksum, inventarios, recuperación de omisión, extracción, verificación y documentación. No implica certificación exhaustiva contra el servidor, restauración funcional de Joomla o autorización de auditoría/POC. El temporal privado remoto permanece pendiente de limpieza autorizada. No hubo nuevas conexiones ni cambios remotos durante la extracción.

## Temporal remoto retirado de su ubicación original — 2026-11-20

El usuario autorizó «limpiar temporal». Mediante la acción normal recuperable del Administrador de archivos de cPanel se trasladó exclusivamente /home/luzinter/luzinterior-original-20261120-144155.tar.gz a la papelera privada /home/luzinter/.trash/. Se comprobó cero coincidencias en el listado de home y la presencia del nombre exacto en la papelera (233,83 MB). No se marcó la eliminación permanente ni se vació la papelera. Por tanto, el archivo sigue siendo recuperable y todavía ocupa cuota: no afirmar liberación de espacio ni eliminación definitiva. Respaldos locales, referencia original/ y archivos web de producción no fueron modificados.

El informe privado REMOTE-TEMP-CLEANUP-20261120.json registra la operación. El Prompt 3 está completado en su alcance local bajo la representación compatible aprobada y sus límites documentados. La purga definitiva no se realizó; requeriría confirmación específica al ejecutar esa acción irreversible. Esta limpieza no autoriza auditoría o implementación.
