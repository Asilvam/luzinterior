# Recuperación selectiva mediante FTPS

## Alcance aprobado

El usuario autorizó recuperar solo la carpeta omitida mediante la cuenta existente luzinter. Utilidad: scripts/recover_luzinterior_ftps.py. Usa únicamente bibliotecas estándar de Python; no se instalaron herramientas o dependencias.

Servidor: s500.v2nets.com, puerto 21, FTPS explícito. El certificado se valida antes de pedir la contraseña, y se protege tanto el canal de control como el de datos. No se admite FTP sin cifrado ni excepciones de certificado.

## Autenticación por el propietario

Ejecutar en Terminal:

```sh
/opt/homebrew/bin/python3 /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/poc-astro/scripts/recover_luzinterior_ftps.py
```

Cuando aparezca el prompt, introducir directamente la contraseña actual de la cuenta luzinter y pulsar Enter. No se verán caracteres ni asteriscos. No enviar la contraseña por chat. La utilidad rechaza entrada sin TTY o que pudiera mostrarse en pantalla; no admite contraseña por argumentos, variables de entorno, archivos o historial de comandos. Se mantiene solo en memoria durante la autenticación.

## Preservación y restricciones

- Comprueba el SHA-256 del TAR previo antes de conectarse.
- Lista únicamente public_html para identificar inequívocamente la carpeta de oración que falta en el TAR por sus bytes de nombre. No recorre raíces de otros dominios o buzones.
- Recupera únicamente ese árbol, con límites conservadores de 20 MiB, 500 archivos y 10 niveles; se detiene si encuentra enlaces, tipos especiales, rutas ambiguas o cambios de tamaño.
- Usa un mapeo Latin-1 reversible para los bytes del protocolo después de autenticar; no renombra ni convierte los nombres archivados. El TAR GNU conserva esos bytes mediante surrogateescape. No extrae rutas incompatibles en APFS.
- Los archivos se reciben en temporales privados sin usar sus nombres originales en el sistema de archivos del Mac. Se registran tamaño y SHA-256 por archivo.
- Genera un TAR suplementario nuevo y un recibo JSON en backups/20261120-144155, fuera de Git; añade el hash del suplemento a SHA256SUMS. No modifica el TAR previo.
- Si falla, cualquier archivo .partial permanece marcado como incompleto. No restablece claves, cambia permisos remotos, elimina archivos del servidor o configura servicios.

## Estado

Utilidad preparada y revisada estáticamente; aún no autenticada ni ejecutada para recuperar archivos. No se añadieron ni ejecutaron pruebas automatizadas. Después de que el propietario introduzca la contraseña, verificar el resultado y actualizar BACKUP-RESULTS.md. original/ debe permanecer vacío hasta aprobar su estrategia de extracción.

## Autenticación pendiente por limitación de la herramienta

Se solicitó una Terminal integrada en la aplicación, que quedó en estado queued. El control automático de iTerm fue rechazado por la herramienta de Computer Use por motivos de seguridad. No se intentó eludirlo mediante otra aplicación de Terminal. Se proporcionó al propietario el comando completo para ejecutar la utilidad manualmente en su Terminal y escribir allí la contraseña oculta. La sesión FTPS de recuperación no se ha autenticado por el agente. La siguiente comprobación será leer el recibo y el TAR suplementario que produzca la ejecución, sin solicitar la contraseña por chat.

## Ejecución del propietario y verificación — 2026-11-20

El propietario ejecutó el comando y autenticó directamente en su Terminal. Se produjo luzinterior-supplement-ftps-20261120T191315Z-c8eb97ea.tar.gz (62.467 bytes), con una carpeta y un archivo Thumbs.db de 102.400 bytes. SHA-256: `50a77434391862dc227c5c399e1db709434c166781e8f467155dc8ac7029e05d`. La comprobación local confirmó gzip/CRC, hash, coincidencia de bytes de nombres, tamaños y hash de contenido con el recibo, ausencia de rutas inseguras o tipos especiales y cero solapamiento con el TAR previo. No se extrajeron ni ejecutaron los originales. La verificación documental no requirió credenciales ni nueva conexión remota. Informe e inventario suplementario privados junto al respaldo.
