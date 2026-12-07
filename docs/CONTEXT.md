# Contexto — Luz Interior

## Propósito

POC local en macOS de restauración digital conservadora (estrategia A) de https://www.luzinterior.org/. Proyecto independiente de Amonra. El sitio antiguo se describe como HTML tradicional, tablas, imágenes, GIF y multimedia; esta descripción procede del usuario y aún no fue auditada.

Preservar identidad espiritual, contenidos, colores de referencia, símbolos, imágenes, fondos y texturas. Corregir defectos sin eliminar el carácter original. Mejorar composición, proporciones, jerarquía, legibilidad, navegación, accesibilidad, rendimiento y adaptación responsive. Música sin reproducción automática.

## Acuerdos vigentes

El contexto maestro fue complementado por la actualización 01.1: Astro estático, trabajo completamente local y Git local. GitHub, Actions, CI/CD, Docker y despliegue no forman parte del alcance actual. Su consideración previa queda como antecedente, no como plan aprobado.

Aplicar KISS, YAGNI, DRY y separación de responsabilidades. Toda dependencia adicional necesita justificación, alternativas y aprobación. Las instrucciones completas están en ../AGENTS.md.

## Estado al 20 de noviembre de 2026

El usuario aprobó crear las carpetas, documentación y Git local. No autorizó instalar Astro, dependencias o implementar la POC. Tampoco se ha realizado la auditoría del sitio. original/ y backups/ se preparan vacíos, fuera del repositorio.

Siguiente etapa propuesta: acordar y autorizar el análisis de solo lectura del sitio original. No iniciar automáticamente.

## Actualización — evaluación del respaldo, 2026-11-20

El usuario autorizó la evaluación previa del respaldo y la inspección de cPanel. El acceso autenticado se consiguió en una pestaña dedicada. Se confirmó la raíz compartida de ambos dominios Luz Interior, otras raíces anidadas y una aplicación dinámica con base de datos. BACKUP-PLAN.md registra evidencia, alcance propuesto y limitaciones.

No se autorizó ni inició la descarga. original/ y backups/ siguen vacíos. La siguiente decisión es aprobar el alcance selectivo y el método; la auditoría técnica/visual de la copia y la implementación continúan pendientes.

## Adquisición local — 2026-11-20

El usuario autorizó proceder por cPanel y realizó la descarga manual del TAR cuando la automatización del botón fue bloqueada. TAR parcial, base SQL, SHA-256 e inventario quedaron preservados fuera de Git. No se avanzó a la auditoría de restauración. Continúan pendientes la recuperación de una carpeta omitida por cPanel y la estrategia de extracción de nombres incompatibles con APFS; original/ permanece vacío. Ver BACKUP-RESULTS.md para el estado vigente.

## Estado actualizado — respaldo local disponible (2026-11-20)

Tras las autorizaciones de respaldo selectivo, recuperación FTPS y representación compatible, se preservaron TAR inicial, suplemento y SQL fuera de Git. original/ contiene 16.741 archivos y 1.602 directorios como referencia de solo lectura, con hashes verificados y mapa reversible para 14 rutas adaptadas. La fase local del Prompt 3 está completada bajo los límites de EXTRACTION.md. Los estados anteriores se conservan como historial. Próxima etapa aún no autorizada: auditoría técnica, visual y de contenidos. Sin Astro, dependencias, commits, remotos o publicación. Temporal privado remoto sin eliminar.

## Actualización de alcance — 2026-12-02

El usuario aprobó la auditoría estática y la documentación de sus hallazgos. Las capturas visuales locales no se pudieron obtener porque el navegador bloqueó file:; no se eludió. Posteriormente aprobó implementar una POC local de cuatro vistas: entrada, bienvenida, portal principal y Oraciones. Astro estático, TypeScript, pnpm, ESLint y Prettier están aprobados junto a los plugins específicos. No React; no audio automático ni Flash; Joomla, formularios y pagos fuera de la muestra. original/ es de solo lectura y permanece fuera del repositorio. No publicar ni hacer commits.
