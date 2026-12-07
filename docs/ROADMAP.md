# Hoja de ruta

| Etapa                          | Alcance                                                     | Estado / autorización                                 |
| ------------------------------ | ----------------------------------------------------------- | ----------------------------------------------------- |
| 0. Preparación local           | Carpetas, documentación y Git local                         | Aprobada; preparada en esta entrega                   |
| 1. Análisis                    | Inspección de solo lectura e inventario con evidencia       | Pendiente de autorización                             |
| 2. Evaluación y propuesta      | Problemas, alternativas y recomendación de restauración     | Pendiente; no iniciar automáticamente                 |
| 3. Discusión y planificación   | Página representativa, alcance y criterios de aceptación    | Pendiente de acuerdo                                  |
| 4. Preparación técnica         | Astro estático, TypeScript, pnpm y herramientas de calidad  | Pendiente de autorización; sin instalaciones actuales |
| 5. Implementación              | Exclusivamente el diseño y alcance aprobados                | No iniciada                                           |
| 6. Validación                  | Contenido, UX, responsive, accesibilidad, rendimiento y SEO | Pendiente de implementación aprobada                  |
| 7. Documentación de resultados | Decisiones, evidencias, limitaciones y pendientes           | Pendiente                                             |

Aplicar el ciclo acordado en cada cambio. La aprobación de una etapa no habilita automáticamente la siguiente. Publicación, servicios remotos e infraestructura de despliegue quedan fuera de esta hoja de ruta de POC.

## Etapa incorporada antes de la auditoría — respaldo selectivo

Evaluación previa autorizada y realizada el 2026-11-20. Consultar BACKUP-PLAN.md. Compresión, descarga, exportación de la base, checksum, inventario y extracción siguen pendientes de aprobación. La auditoría de restauración comenzará sobre la copia local solo con su propia autorización. No se cambia el alcance de POC local ni se introduce infraestructura de despliegue.

## Estado del respaldo — 2026-11-20

TAR parcial, SQL, checksums e inventarios preservados. Extracción pendiente por incompatibilidades de nombres; recuperación de una carpeta omitida pendiente. No iniciar la auditoría técnica/visual ni la POC. Consultar BACKUP-RESULTS.md antes de continuar.

## Estado vigente del respaldo — recuperación FTPS verificada (2026-11-20)

La omisión conocida está recuperada en un suplemento privado verificado. TAR inicial, suplemento y SQL preservados con checksums; inventarios separados sin sobrescritura. Extracción pendiente de aprobar estrategia para ocho rutas no UTF-8 y seis pares con diferencias de mayúsculas. original/ permanece vacío. Prompt 3 todavía en curso; auditoría y POC no autorizadas.

## Estado vigente — fase local de respaldo completada (2026-11-20)

Extracción compatible aprobada, realizada y verificada: original/ disponible como referencia privada de solo lectura, TAR y SQL intactos, mapa reversible e informes fuera de Git. Consultar EXTRACTION.md. El Prompt 3 queda completado en su alcance local con límites documentados. Limpieza remota opcional pendiente de autorización. Próxima etapa recomendada: auditoría técnica/visual y de contenidos; no iniciarla sin aprobación propia. Astro, implementación y publicación continúan pendientes.

## Temporal remoto retirado de su ubicación original — 2026-11-20

El usuario autorizó «limpiar temporal». Mediante la acción normal recuperable del Administrador de archivos de cPanel se trasladó exclusivamente /home/luzinter/luzinterior-original-20261120-144155.tar.gz a la papelera privada /home/luzinter/.trash/. Se comprobó cero coincidencias en el listado de home y la presencia del nombre exacto en la papelera (233,83 MB). No se marcó la eliminación permanente ni se vació la papelera. Por tanto, el archivo sigue siendo recuperable y todavía ocupa cuota: no afirmar liberación de espacio ni eliminación definitiva. Respaldos locales, referencia original/ y archivos web de producción no fueron modificados.

El informe privado REMOTE-TEMP-CLEANUP-20261120.json registra la operación. El Prompt 3 está completado en su alcance local bajo la representación compatible aprobada y sus límites documentados. La purga definitiva no se realizó; requeriría confirmación específica al ejecutar esa acción irreversible. Esta limpieza no autoriza auditoría o implementación.

## Estado actualizado — 2026-12-02

Las etapas de auditoría estática y documentación se completaron en parte; la evaluación visual renderizada sigue pendiente de capturas. El usuario aprobó para implementación local: entrada, bienvenida, portal y página de Oraciones, con identidad original, navegación responsive, sin autoplay/Flash y sin Joomla, formularios ni pagos. La fase técnica está aprobada. No desplegar ni crear commits.

## Estado vigente — 2026-12-02, tras aprobación de implementación

La matriz histórica superior conserva el estado en que se registró inicialmente y queda actualizada por este resumen. Preparación local, auditoría estática y documentación: completadas con límites visuales descritos en AUDIT.md y CAPTURAS-PENDIENTES.md. Implementación aprobada: primera POC de cuatro páginas generada en Astro estático. Validación técnica completa (astro check, ESLint, Prettier y build). Falta la revisión visual del usuario en navegador y discutir cualquier ajuste antes de otro cambio. No se inicia una nueva funcionalidad o etapa sin su aprobación.
