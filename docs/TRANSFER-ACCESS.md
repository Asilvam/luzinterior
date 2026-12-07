# Evaluación de accesos para recuperar el directorio omitido

Fecha: 20 de noviembre de 2026 (America/Santiago).

## Autorización y límites

El usuario autorizó evaluar SFTP/SSH existente para recuperar la carpeta omitida, sin habilitar servicios ni cambiar claves. Posteriormente indicó que no tiene una conexión configurada. Se evaluó también la tercera alternativa del plan original, FTPS, únicamente con metadatos y una negociación TLS sin autenticación. No se descargó contenido adicional en esta evaluación.

## SSH/SFTP

- Clientes ssh, sftp, scp y rsync disponibles en macOS.
- No existe ~/.ssh/config local. No se encontraron entradas relacionadas legibles de Luz Interior en known_hosts; no se alteró ese archivo ni se examinó el contenido de claves privadas.
- cPanel → Acceso a SSH → Administrar claves SSH muestra que no hay claves públicas ni privadas instaladas.
- cPanel → Información del servidor muestra sshd activo a nivel del servidor. Esto no confirma que la cuenta tenga shell o SFTP permitido.
- Una única conexión TCP al puerto estándar 22 de 207.210.102.120 agotó el tiempo de espera. No se efectuó un escaneo de puertos ni se intentó autenticación.

Conclusión: no hay una conexión SSH/SFTP existente utilizable con los datos disponibles. No se afirma que SSH esté deshabilitado: podría utilizar otro puerto o restricciones de red/cuenta. No se generaron, importaron ni autorizaron claves, ni se habilitó shell.

## FTPS existente

cPanel → Cuentas de FTP → Cuentas especiales muestra la cuenta administrativa existente luzinter, con raíz /home/luzinter. La consulta de Configurar cliente de FTP solo desplegó parámetros; no creó ni modificó cuentas.

Parámetros mostrados por el panel: ftp.luzinterior.org y puerto 21 para FTPS explícito. El servidor respondió como Pure-FTPd con TLS, pero la validación de certificado para ese hostname falló por discrepancia de nombre. La conexión se cerró sin enviar credenciales. No se desactivó la validación de certificado ni se continuó por FTP sin cifrado.

El nombre corto del servidor en cPanel es s500. La resolución inversa de la IP confirmada devolvió s500.v2nets.com, y la resolución directa de ese hostname devolvió la misma IP, 207.210.102.120. Una negociación independiente contra s500.v2nets.com:21 confirmó:

- AUTH TLS aceptado (234).
- TLS 1.3.
- Certificado validado mediante la CA de confianza y el nombre del servidor.
- SAN del certificado: s500.v2nets.com.
- Sin autenticación ni transferencia de archivos.

Por tanto, el endpoint propuesto es s500.v2nets.com:21, FTPS explícito. Se utiliza el nombre correcto del servidor con verificación completa, no una excepción de seguridad.

No se encontraron Cyberduck, FileZilla, Transmit o ForkLift en /Applications o ~/Applications. No se instalaron clientes. Las bibliotecas estándar de Python permiten evaluar una transferencia FTPS sin añadir dependencias.

## Plan propuesto, pendiente de aprobación

1. Autorizar la recuperación selectiva mediante FTPS con la cuenta existente, sin crear cuentas ni cambiar permisos.
2. Preparar una utilidad local de preservación con bibliotecas estándar. La contraseña se introduciría directamente por el propietario en su Terminal mediante un prompt sin eco; no se enviaría por chat, se guardaría en el proyecto, en argumentos de comandos o en registros.
3. Mantener TLS y la validación del certificado en el canal de control y en las transferencias de datos.
4. Limitar el listado a public_html y la descarga al directorio omitido una vez identificado de forma inequívoca por sus bytes de nombre. No recorrer otros sitios o buzones.
5. Preservar los contenidos y bytes de nombres en un TAR suplementario local, fuera de Git. No escribir nombres incompatibles directamente en APFS, renombrar en producción o sobrescribir el TAR existente.
6. Generar checksum e inventario del suplemento y contrastarlo con el faltante. Si la cuenta no autentica o no se puede delimitar la carpeta, detenerse con un diagnóstico concreto; no cambiar su contraseña o permisos.

Esta aprobación de transferencia no autorizaría por sí sola recodificar nombres o resolver las colisiones al extraer en original/. Ese acuerdo sigue pendiente, según BACKUP-RESULTS.md. No se elimina el temporal remoto sin autorización específica.
