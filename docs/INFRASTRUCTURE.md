# Infraestructura y entorno

## Entorno local observado — 20 de noviembre de 2026

- macOS 26.6.2, arm64.
- Directorio habitual: /Users/alejandrosilvamonsalve/Documents/Develop.
- Node.js activo y predeterminado en nvm: 24.22.2; nvm 0.41.0.
- Versiones Node instaladas: 18.20.4, 20.20.2, 22.14.0, 22.19.0, 22.20.0, 22.22.1, 22.22.2, 23.8.0, 23.11.1, 24.22.0, 24.22.2 y 26.4.0.
- pnpm 12.18.0; Git 2.50.1; Python 3.15.2.
- Espacio observado: aproximadamente 55 GiB disponibles, volumen al 88 %. Recalcular antes de descargas o respaldos voluminosos.
- Herramientas: curl, rg, jq, file, sips, tidy y xmllint; navegador con inspección.
- No se detectaron ESLint/Prettier globales, ImageMagick, FFmpeg ni PIL/bs4/lxml/tinycss2/requests/imageio en el Python activo. No se instalaron; las herramientas multimedia adicionales no son un requisito de esta preparación.
- El usuario tiene escritura en Develop. La sesión restringida requiere autorización para escribir allí; no confundir esa restricción con los permisos del propietario.
- Los perfiles contienen rutas heredadas de Node 14 y dos ubicaciones de nvm. Node activo funciona; los perfiles no se modificaron.

## Infraestructura remota — antecedentes del usuario, no verificados

| Dato                  | Antecedente                                                             |
| --------------------- | ----------------------------------------------------------------------- |
| Proveedor / plan      | V2Networks Chile; Hosting Inicial - Plan Profesional                    |
| Dominio principal     | luzinterior.org                                                         |
| IP compartida         | 207.210.102.120                                                         |
| Directorio de cuenta  | /home/luzinter                                                          |
| Almacenamiento        | 15 GB; 9,82 GB disponibles observados                                   |
| RAM                   | Compartida, 1 GB                                                        |
| Dominios adicionales  | 4 de 6 utilizados                                                       |
| Herramientas visibles | Git Version Control, SSH, Setup Node.js App, Let's Encrypt, JetBackup 5 |
| Dominio adicional     | luzinterior.cl; inscripción hasta 12/03/2029 según el usuario           |

Pendientes de confirmar: document root, DNS públicos, permisos efectivos y vigencia de estos datos. No se accedió ni modificó ningún servicio remoto. Estas capacidades no son necesarias para la POC local.

## Decisión de alcance

Sin GitHub, remotos, Actions, CI/CD, Docker, contratación, publicación o servicios cloud añadidos. No fijar una arquitectura de despliegue en esta etapa.

## Verificación de solo lectura — 2026-11-20

cPanel autenticado confirma luzinterior.org como dominio principal, usuario luzinter, IP compartida 207.210.102.120 y home /home/luzinter. Ambos dominios Luz Interior tienen document root /home/luzinter/public_html. Otras cuatro raíces web están anidadas allí: amonra.cl, cadenasdeoracion.org, fundacionliara.org y sanacionplaneta.org. No se modificaron DNS, raíces ni redirecciones.

Uso de public_html: 733,55 MiB en disco, incluyendo otros sitios. Existe la base luzinter_oracion, mostrada con 241,45 KB y referenciada por cadenadeoracion/configuration.php. Se confirmó acceso de listado y vista de archivos, no compresión o transferencia. SSH/SFTP y FTPS no se han probado. Más detalle en BACKUP-PLAN.md.

## Accesos de transferencia observados — 2026-11-20

Nombre corto del servidor en cPanel: s500. DNS inverso y directo corroboran s500.v2nets.com → 207.210.102.120. sshd y ftpd aparecen activos a nivel servidor; no prueban permisos de cuenta. No hay claves SSH instaladas y no se confirmó acceso por el puerto 22. FTPS explícito en s500.v2nets.com:21 pasó la validación CA/hostname y negoció TLS 1.3 sin autenticación. ftp.luzinterior.org, anunciado por el panel, falló por discrepancia de hostname en el certificado. No se aplicaron excepciones. Cuenta FTP administrativa existente: luzinter. Detalles y plan pendiente en TRANSFER-ACCESS.md.

## Almacenamiento local de referencia — 2026-11-20

Extracción compatible completada en /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior/original/; archivos 0400 y directorios 0500. Copia e inventarios fuera del único repositorio poc-astro/. Respaldo y mapa reversible privados en backups/20261120-144155. Se observaron aproximadamente 53 GiB disponibles antes de extraer, frente a unos 303,16 MiB lógicos de archivos. Sin montajes adicionales, instalaciones, acceso remoto o modificaciones de infraestructura en esta operación. La limpieza del temporal privado remoto sigue pendiente de aprobación.

## Temporal remoto retirado de su ubicación original — 2026-11-20

El usuario autorizó «limpiar temporal». Mediante la acción normal recuperable del Administrador de archivos de cPanel se trasladó exclusivamente /home/luzinter/luzinterior-original-20261120-144155.tar.gz a la papelera privada /home/luzinter/.trash/. Se comprobó cero coincidencias en el listado de home y la presencia del nombre exacto en la papelera (233,83 MB). No se marcó la eliminación permanente ni se vació la papelera. Por tanto, el archivo sigue siendo recuperable y todavía ocupa cuota: no afirmar liberación de espacio ni eliminación definitiva. Respaldos locales, referencia original/ y archivos web de producción no fueron modificados.

El informe privado REMOTE-TEMP-CLEANUP-20261120.json registra la operación. El Prompt 3 está completado en su alcance local bajo la representación compatible aprobada y sus límites documentados. La purga definitiva no se realizó; requeriría confirmación específica al ejecutar esa acción irreversible. Esta limpieza no autoriza auditoría o implementación.

## Vista previa publicada — 2026-12-05

A petición y con autorización expresa del usuario, se creó `poc.luzinterior.org` en cPanel con document root independiente `/home/luzinter/poc.luzinterior.org`. El dominio principal conserva `/home/luzinter/public_html`. La publicación es una excepción aprobada a la decisión inicial de mantener la POC exclusivamente local; no se configuraron GitHub, CI/CD ni despliegues automáticos.

Se subió y extrajo el build estático de las cuatro rutas (`/`, `/bienvenida/`, `/luz-interior/`, `/oraciones/`). Paquete local: `/private/tmp/luzinterior-poc-preview-20261205.zip`, SHA-256 `c7a5f2d533372eedb7acc8f2f1520c62c79750cb8e33ff0f2567779758b68282`. El ZIP se movió fuera del directorio web a `/home/luzinter/` después de extraerlo. Permanecen intactos los archivos predeterminados de cPanel en la nueva raíz.

Verificación en navegador: las cuatro rutas cargan por HTTPS, todas las imágenes de las páginas completaron correctamente, se cargaron las hojas de estilo y todas las páginas declaran `noindex, nofollow`. `robots.txt` bloquea el rastreo. Bienvenida y Oraciones fueron inspeccionadas visualmente tras corregir legibilidad. La vista previa es deliberadamente parcial: los enlaces a secciones aún no restauradas llevan al sitio original. No se modificaron el sitio principal ni sus archivos.
