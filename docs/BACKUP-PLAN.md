# Respaldo del sitio original — evaluación y plan

Estado: evaluación previa realizada; descarga, compresión, exportación SQL y extracción NO autorizadas todavía. Fecha de revisión: 20 de noviembre de 2026, zona America/Santiago.

## Acceso y evidencia

Se accedió a una sesión autenticada de cPanel del usuario luzinter, mediante Brave, en modo de solo lectura. El primer intento de controlar una pestaña existente agotó el tiempo de conexión; una activación de ventana con título ajeno fue rechazada por la revisión automática. Se continuó por una pestaña dedicada al enlace autorizado de cPanel, que sí respondió. No se solicitaron contraseñas, se alteraron permisos, se crearon tokens ni se almacenaron URLs de sesión en esta documentación.

Evidencia: tabla Dominios; listado del Administrador de archivos; tabla Uso del disco y su desglose de public_html; listado Manage My Databases; vista de código de archivos PHP, sin ejecutarlos ni transcribir credenciales. No se leyeron buzones ni datos de tablas SQL.

## Raíz real y relación de dominios

| Dominio                    | Document root confirmado en cPanel              |
| -------------------------- | ----------------------------------------------- |
| luzinterior.org, principal | /home/luzinter/public_html                      |
| luzinterior.cl             | /home/luzinter/public_html                      |
| amonra.cl                  | /home/luzinter/public_html/amonra.cl            |
| cadenasdeoracion.org       | /home/luzinter/public_html/cadenasdeoracion.org |
| fundacionliara.org         | /home/luzinter/public_html/fundacionliara.org   |
| sanacionplaneta.org        | /home/luzinter/public_html/sanacionplaneta.org  |

La tabla de cPanel muestra seis dominios y marca ambos Luz Interior como Not Redirected. Una consulta pública DNS/HEAD observó 207.210.102.120 para www.luzinterior.org y www.luzinterior.cl; la segunda terminó en http://www.luzinterior.org/, mientras la primera respondió 200 sobre HTTPS. La capa responsable de esa redirección no se determinó. Compartir carpeta está confirmado por cPanel, no inferido de la IP. No se modificó la redirección ni HTTPS.

No copiar íntegramente public_html: contiene físicamente otros sitios. No respaldar /home/luzinter completo ni usar el respaldo de cuenta o de home como sustituto del alcance selectivo.

## Alcance propuesto

Incluir los archivos y directorios propios de Luz Interior dentro de public_html, conservando rutas relativas, mayúsculas/minúsculas, contenido, recursos multimedia y archivos ocultos como .htaccess. Conservar también código antiguo dentro del alcance aunque no vaya a ejecutarse en la POC.

Excluir obligatoriamente las cuatro raíces independientes: amonra.cl/, cadenasdeoracion.org/, fundacionliara.org/ y sanacionplaneta.org/.

Excluir provisionalmente, hasta clasificar su pertenencia: oraculos.cl/, www.cadenasdeoracion.org/ y www.sanacionplaneta.org/. Estas tres carpetas existen, pero no figuran como raíces independientes en la tabla actual. No se inspeccionó su contenido. Si un recurso de Luz Interior depende de ellas, registrar la dependencia y pedir una decisión sobre los recursos específicos; no ampliar el respaldo al sitio completo.

No confundir cadenadeoracion/ (aplicación interna identificada) con cadenasdeoracion.org/ (raíz de otro dominio), ni fundacion/ o planeta/ con las raíces de los otros dominios. No eliminar directorios solo por semejanza del nombre.

Excluir buzones y datos de cuenta: mail/, etc/ de la cuenta, logs globales, temporales globales, claves SSH, certificados privados, configuraciones de cPanel y respaldos de otros sitios. Se encuentran fuera del alcance web selectivo; no navegar ni exportar correos.

## Componentes dinámicos y base asociada

El listado inmediato de public_html contiene 901 entradas, incluidos archivos, carpetas y raíces de otros dominios. No es el número total de archivos recursivos del sitio.

Se encontraron gracias.php, mail.php, servicios_sanacion.php y velas.php. La vista de código muestra llamadas mail() en los tres primeros; no se detectaron referencias de conexión SQL en esos cuatro archivos revisados. Esto no demuestra que todo el sitio sea estático.

cadenadeoracion/ contiene una aplicación Joomla antigua: administrator/, components/, includes/, libraries/, modules/, plugins/, templates/, index.php y configuration.php, además de un paquete llamado Joomla_1.5.20-Spanish-pack_completo.zip. No se dedujo la versión instalada solamente por el nombre del paquete.

La configuración JConfig en cadenadeoracion/configuration.php referencia exactamente la base luzinter_oracion y un controlador MySQL. cPanel muestra una base con ese nombre, de 241,45 KB, y un usuario con privilegios. No se copiaron nombres de usuario ni contraseñas de la configuración. No se abrieron tablas ni se comprobó la operatividad de la aplicación.

Recomendación: incluir una exportación lógica de esa base, como artefacto separado, solo tras aprobación del respaldo. No exportar todas las bases por comodidad. Si se descubre que comparte tablas con otro sitio, delimitar el alcance antes de exportar. La asociación con esta aplicación sí está confirmada; uso exclusivo por Luz Interior no está probado.

La presencia de _vti_* y cgi-bin es evidencia de componentes heredados. La inspección recursiva de código, posibles bases en archivos y otras dependencias queda pendiente. No ejecutar el código antiguo en producción ni localmente para obtener el respaldo.

## Estimación de volumen

El panel define sus MB como 1.048.576 bytes (MiB). Son cifras de uso en disco, que pueden diferir del tamaño lógico y reflejar datos no actualizados al segundo.

| Selección / carpeta                             | Uso observado                 |
| ----------------------------------------------- | ----------------------------- |
| public_html completo, no descargar              | 769.187.840 bytes; 733,55 MiB |
| amonra.cl                                       | 191.668.224 bytes; 182,79 MiB |
| cadenasdeoracion.org                            | 100.532.224 bytes; 95,88 MiB  |
| fundacionliara.org                              | 27.656.192 bytes; 26,38 MiB   |
| sanacionplaneta.org                             | 31.887.360 bytes; 30,41 MiB   |
| Resto tras excluir esas cuatro raíces           | 417.443.840 bytes; 398,11 MiB |
| oraculos.cl, exclusión provisional              | 54.874.112 bytes; 52,33 MiB   |
| www.cadenasdeoracion.org, exclusión provisional | 4.096 bytes                   |
| www.sanacionplaneta.org, exclusión provisional  | 1.470.464 bytes; 1,40 MiB     |
| Selección provisional tras siete exclusiones    | 361.095.168 bytes; 344,37 MiB |

La base muestra 241,45 KB; el tamaño de un SQL exportado será distinto. El tamaño comprimido no está medido y no se promete una tasa de compresión: imágenes, audio y archivos ya comprimidos reducen ese beneficio. Reservar inicialmente al menos 1,5 GiB locales para archivo, extracción y margen, y volver a medir antes de transferir. No tomar el uso total de la cuenta como tamaño del sitio.

## Evaluación de métodos, en el orden solicitado

1. **Administrador de archivos de cPanel — recomendado condicionalmente.** Acceso confirmado. Permite seleccionar elementos, comprimir y descargar un archivo por sesión autenticada. La selección debe excluir las siete carpetas descritas y verificarse antes de comprimir. La ubicación del archivo debe establecerse desde el inicio fuera de todas las raíces web, por ejemplo un archivo nuevo bajo /home/luzinter/, comprobando que el destino sea privado y no exista. No crearlo primero en public_html para moverlo después. No se ha realizado ninguna compresión.
2. **SFTP o SSH autorizado — segunda opción.** cPanel ofrece gestión de acceso SSH, pero no se verificaron shell, puerto, autenticación ni SFTP. Con acceso existente, permitiría una transferencia selectiva o un archivo generado en flujo hacia el Mac, sin crear una copia en el servidor. No habilitar acceso, generar claves ni cambiar permisos para probarlo sin autorización específica. Puede ser preferible si se requiere cero escritura temporal remota o no se puede seleccionar el alcance de forma fiable en cPanel.
3. **FTPS — tercera opción.** No se verificaron disponibilidad, modo TLS, puerto, certificado ni cliente. Usar transferencia binaria y conservar nombres, recursos y marcas temporales cuando sea posible. No sustituirlo por FTP sin cifrado ni desactivar validación de certificados. Las bases de datos requieren una exportación separada.
4. **wget de recursos públicos — última alternativa.** No proporciona el código PHP del servidor, bases de datos, configuraciones ni necesariamente archivos no enlazados. No se consideraría una copia íntegra del sitio. Restringir dominios y rutas, excluir otros sitios anidados incluso aunque sean accesibles bajo el mismo host, limitar carga y registrar fallos. No convertir enlaces ni recodificar el único ejemplar preservado. No se ejecutó wget.

La documentación oficial de cPanel confirma las columnas de raíces y redirecciones en [Domains](https://docs.cpanel.net/cpanel/domains/domains/), la compresión a un destino especificado y las acciones Ver/Descargar en [File Manager](https://docs.cpanel.net/cpanel/files/file-manager/), y las limitaciones de medición en [Disk Usage](https://docs.cpanel.net/cpanel/files/disk-usage/). Son capacidades generales; no sustituyen las verificaciones de esta cuenta.

## Plan de descarga pendiente de aprobación

1. Acordar las siete exclusiones y si la exportación de luzinter_oracion se incluye. Clasificar cualquier dependencia dudosa sin descargar otros sitios.
2. Revalidar raíces, selección, espacio y destino privado del archivo. Comprobar metadatos o enlaces que pudieran sacar el alcance de su carpeta; no seguir enlaces simbólicos externos.
3. Tras autorización, generar solo el archivo selectivo en una ubicación privada fuera de public_html y de las otras raíces, sin modificar archivos existentes. Si cPanel no permite garantizar selección y destino, detenerse y proponer el método siguiente.
4. Descargar mediante la sesión autenticada a backups/, fuera de Git. No generar enlaces públicos. Exportar solamente la base aprobada mediante un mecanismo de descarga autenticado, sin dejar SQL en la raíz web.
5. Conservar intacto el archivo recibido. Generar SHA-256 local y, si hay un mecanismo remoto autorizado, comparar con el hash de origen. Un hash local por sí solo fija una referencia de integridad; no demuestra que el alcance de origen esté completo.
6. Revisar la lista del archivo antes de extraer: rutas relativas seguras, ausencia de las exclusiones, enlaces simbólicos, codificación y colisiones por mayúsculas o normalización Unicode. El panel muestra algunos nombres con caracteres problemáticos; no renombrarlos ni recodificarlos automáticamente. Detenerse si macOS no permite representarlos fielmente.
7. Extraer en original/ solo cuando esté vacío, conservando la estructura relativa del sitio y los metadatos que el formato soporte. No sobrescribir ni modificar los archivos extraídos. Mantener inventarios y manifiestos fuera de original/.
8. Generar inventario de archivos con ruta, tipo, tamaño, fecha de modificación y SHA-256, además de directorios y enlaces. Conservar inventarios detallados junto al respaldo, fuera de Git, y resumir resultados sin secretos en docs/.
9. Registrar fecha local y UTC, fuente sin token de sesión, método, alcance, exclusiones, tamaños, hashes, resultados y limitaciones. No copiar valores de credenciales a documentación, historial de comandos o repositorio.
10. Cualquier limpieza de un archivo temporal remoto requerirá autorización; no eliminar originales ni efectuarla automáticamente. Si queda un archivo privado temporal, registrar su ubicación y pendiente de limpieza.

## Limitaciones actuales

No se generaron ni descargaron respaldos; original/ y backups/ siguen vacíos. No se exportó SQL. No se verificaron permisos de compresión en el destino privado, SFTP/SSH o FTPS. No se validó uso exclusivo de la base, dependencias recursivas o pertenencia definitiva de tres carpetas. No se promete conservación forense de propietarios, ACL o atributos extendidos mediante un archivo de cPanel. La consistencia de una aplicación dinámica durante la copia debe acordarse sin detener ni modificar producción por iniciativa propia.

## Evolución del plan — ejecución autorizada, 2026-11-20

El usuario autorizó «ddale cpanel». Se ejecutó la selección propuesta, se preservaron el TAR parcial y el SQL, y se generaron SHA-256 e inventarios. El estado actual y los impedimentos encontrados están en BACKUP-RESULTS.md; el encabezado inicial de este plan se conserva como antecedente previo a la autorización. No se extrajeron archivos debido a seis rutas no UTF-8 y seis pares de nombres con diferencias de mayúsculas. No se recuperó todavía una carpeta omitida por cPanel.
