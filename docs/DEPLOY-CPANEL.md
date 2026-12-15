# Publicación manual de Luz Interior POC en cPanel

Por ahora dejaremos GitHub Actions pendiente y actualizaremos la POC manualmente desde el Mac mediante cPanel, sin costos adicionales de despliegue.

## 1. Actualizar el proyecto local desde GitHub

Abre Terminal y ejecuta:

```bash
cd ~/Documents/Develop/luzinterior/poc-astro
git checkout main
git pull origin main
pnpm install --frozen-lockfile
pnpm build
```

Si la compilación termina correctamente, tendrás la versión actualizada en `dist/`. Si algún comando falla, no continúes.

## 2. Comprimir la versión compilada

Desde el mismo directorio, ejecuta:

```bash
cd dist
zip -r ~/Desktop/luzinterior-poc.zip .
cd ..
```

Antes de ejecutar estos comandos, elimina o renombra cualquier ZIP anterior con el mismo nombre en el escritorio, para evitar conservar archivos obsoletos dentro del paquete.

Esto generará `luzinterior-poc.zip` en tu escritorio, listo para subir.

## 3. Subir a cPanel

Entra al **Administrador de archivos** y abre:

```text
/home/luzinter/poc.luzinterior.org/
```

Estructura esperada después de la publicación:

```text
/home/luzinter/
├── public_html/          (NO TOCAR)
└── poc.luzinterior.org/
    ├── assets/
    ├── _astro/
    ├── oraciones/
    ├── tarea-personal/
    ├── index.html
    └── robots.txt
```

- Haz un respaldo de la POC actual fuera del directorio público.
- Presiona **Cargar**.
- Selecciona `luzinterior-poc.zip`.
- Regresa al administrador de archivos.
- Selecciona el ZIP y presiona **Extraer**.
- Confirma el directorio de destino y la sobrescritura de archivos existentes.
- Conserva los archivos de configuración del hosting, especialmente `.htaccess` y `.well-known/`.
- Elimina el ZIP subido después de extraerlo correctamente.

## 4. Verificar la actualización

Abre [poc.luzinterior.org](https://poc.luzinterior.org/) y fuerza la recarga del navegador con `Cmd + Shift + R`.

Comprueba especialmente:

- [Tarea Personal](https://poc.luzinterior.org/tarea-personal/)
- [Oraciones Elementales](https://poc.luzinterior.org/oraciones/index_elementales/)
- [Oraciones](https://poc.luzinterior.org/oraciones/)

**Importante:** este procedimiento sobrescribe los archivos existentes, pero no elimina automáticamente recursos obsoletos de versiones anteriores.

La cuenta FTP, los Secrets y el workflow pueden quedar preparados para cuando se resuelva el problema de facturación de GitHub. No interfieren con la publicación manual.
