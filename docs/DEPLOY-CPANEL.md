# Manifiesto de despliegue manual — Luz Interior POC

## 1. Objetivo

Actualizar de forma segura, reproducible y controlada la POC alojada en cPanel desde GitHub, sin modificar el sitio original.

## 2. Infraestructura

| Parámetro | Valor |
|---|---|
| Proyecto | Luz Interior POC |
| Framework | Astro |
| Repositorio | https://github.com/Asilvam/luzinterior.git |
| Rama | main |
| Gestor de paquetes | pnpm |
| Compilación | Estática |
| Salida | dist/ |
| Hosting | V2Networks / cPanel |
| URL | https://poc.luzinterior.org/ |
| Raíz remota | /home/luzinter/poc.luzinterior.org/ |

## 3. Restricciones

- No modificar /home/luzinter/public_html/ ni el sitio original.
- Publicar exclusivamente el contenido de dist/, nunca el código fuente.
- Respaldar antes de publicar; no publicar si falla la compilación.
- Mantener las restricciones de indexación y no almacenar credenciales en Git.

## 4. Procedimiento paso a paso

### 1. Acceder al proyecto local

```bash
cd ~/Documents/Develop/luzinterior/poc-astro
git status
```

Si existen cambios locales pendientes, resolverlos antes de continuar.

### 2. Actualizar desde GitHub

```bash
git checkout main
git pull --ff-only origin main
git log -1 --oneline
```

Registrar el commit que se publicará.

### 3. Verificar el entorno

```bash
node -v
pnpm -v
```

Usar las versiones compatibles declaradas en package.json.

### 4. Instalar dependencias y compilar

```bash
pnpm install --frozen-lockfile
pnpm build
ls -lah dist/
```

Detenerse ante cualquier error. Comprobar que dist/ contiene HTML y recursos estáticos.

### 5. Generar el ZIP

Desde la raíz del proyecto:

```bash
COMMIT=$(git rev-parse --short HEAD)
ZIP="$HOME/Desktop/luzinterior-poc-$(date +%Y%m%d-%H%M%S)-$COMMIT.zip"
(cd dist && zip -r "$ZIP" .)
unzip -t "$ZIP"
```

El ZIP contiene directamente los archivos compilados, no una carpeta dist superior. Revisar que no incluya archivos de configuración del hosting que puedan sobrescribirse accidentalmente.

### 6. Acceder a cPanel

Abrir Administrador de archivos y seleccionar exclusivamente:

`/home/luzinter/poc.luzinterior.org/`

### 7. Respaldar la versión existente

Comprimir los archivos actuales de la POC y guardar el respaldo fechado fuera de la raíz pública, por ejemplo en /home/luzinter/backups-poc/. Verificar que el respaldo sea recuperable. No eliminar la versión existente antes de respaldarla.

### 8. Cargar el ZIP

1. Presionar Cargar.
2. Seleccionar el ZIP del escritorio.
3. Esperar el 100 % de la transferencia.
4. Regresar al administrador de archivos y actualizar el listado.

### 9. Extraer la nueva versión

1. Seleccionar el ZIP y presionar Extraer.
2. Confirmar destino /home/luzinter/poc.luzinterior.org/.
3. Permitir la sobrescritura de archivos de la aplicación.
4. Verificar que la extracción termine sin errores.

### 10. Conservar la configuración del hosting

No eliminar ni sobrescribir innecesariamente .well-known/, .ftpquota, .htaccess, .user.ini, php.ini y cgi-bin/. Verificar que robots.txt mantiene las restricciones de rastreo.

### 11. Limpiar el ZIP

Eliminar únicamente el ZIP cargado tras extraerlo correctamente. Conservar el respaldo privado.

## 5. Validación posterior

### Visual

Abrir las siguientes rutas en https://poc.luzinterior.org y forzar recarga con Cmd + Shift + R:

- /
- /bienvenida/
- /luz-interior/
- /oraciones/
- /oraciones/index_elementales/
- /tarea-personal/

Comprobar imágenes, fondos, texturas, marcos, tipografías, navegación, música, diseño móvil y las correcciones del commit publicado.

### HTTP

```bash
curl -I https://poc.luzinterior.org/
curl -I https://poc.luzinterior.org/oraciones/
curl -I https://poc.luzinterior.org/tarea-personal/
```

Resultado esperado: HTTP 200.

### Integridad

Desde la raíz del proyecto:

```bash
shasum -a 256 dist/tarea-personal/index.html
curl -fsSL https://poc.luzinterior.org/tarea-personal/ | shasum -a 256
```

Los valores deben coincidir si el servidor entrega el HTML sin modificaciones.

### Indexación

```bash
curl -fsSL https://poc.luzinterior.org/robots.txt
curl -fsSL https://poc.luzinterior.org/ | grep -i robots
```

Verificar bloqueo de rastreo y directivas noindex, nofollow.

## 6. Reversión (rollback)

1. Suspender nuevas publicaciones.
2. Identificar el respaldo anterior.
3. Conservar una copia privada de la versión fallida para diagnóstico.
4. Restaurar el respaldo en la raíz de la POC.
5. Identificar y retirar únicamente los archivos nuevos que no existían en el respaldo.
6. Conservar la configuración de cPanel.
7. Validar nuevamente rutas y recursos.
8. Registrar el incidente.

No intervenir el sitio original.

## 7. Registro de publicaciones

| Campo | Registro |
|---|---|
| Fecha y hora | |
| Responsable | |
| Rama | main |
| Commit publicado | |
| ZIP | |
| Respaldo anterior | |
| Resultado de compilación | |
| Resultado de publicación | |
| Validación visual | |
| Validación técnica | |
| Observaciones | |

## 8. Automatización futura

El workflow [.github/workflows/deploy-poc.yml](../.github/workflows/deploy-poc.yml) está diseñado para compilar y publicar desde main mediante FTPS cifrado y GitHub Secrets, exclusivamente en la POC.

Al 15 de diciembre de 2026, GitHub Actions está bloqueado por un problema de facturación. La transferencia automática todavía no ha sido validada. Utilizar el procedimiento manual mientras persista el bloqueo.

## 9. Criterios de aceptación

- Compilación correcta y respaldo recuperable.
- Transferencia y extracción sin errores.
- Páginas y recursos funcionales.
- Validación visual y técnica completada.
- Restricciones de indexación conservadas.
- Commit publicado registrado.
- Sitio original intacto.

## 10. Consideraciones técnicas

La extracción con sobrescritura no elimina archivos obsoletos. Su limpieza requiere identificación y revisión previa. Astro genera un sitio estático: no requiere un proceso Node.js permanente en cPanel.

Véase también [Infraestructura](INFRASTRUCTURE.md).
