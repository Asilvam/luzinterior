# Luz Interior — instrucciones del proyecto

## Autoridad y alcance

Este documento registra el contexto maestro, su actualización 01.1 y la preparación local aprobada por el usuario el 20 de noviembre de 2026. Las instrucciones explícitas posteriores del usuario prevalecen. Conservar las decisiones e información histórica relevantes; no reiniciar el proyecto ni descartar acuerdos anteriores.

Luz Interior es un proyecto independiente de Amonra. No reutilizar su repositorio, configuración, dependencias ni recursos sin una autorización específica. Las referencias a Luz Interior existentes en Amonra no constituyen esta POC.

## Objetivo e identidad

Construir localmente en macOS una prueba de concepto de restauración digital conservadora del sitio https://www.luzinterior.org/ (estrategia A). El propietario aprecia su identidad visual y espiritual.

Preservar contenidos, concepto espiritual, paleta original como referencia, imágenes, símbolos, fondos y texturas. La fidelidad visual no exige reproducir defectos. Identificar y proponer correcciones de proporciones, alineaciones, descuadres, márgenes, espaciados, composición, equilibrio, deformación de imágenes, consistencia cromática, contraste, legibilidad, tipografía, jerarquía, navegación, adaptación responsive, accesibilidad y rendimiento. Desactivar la reproducción automática de música; cualquier reproducción debe partir de una acción del visitante. Evitar imponer tendencias que eliminen el carácter original.

Actuar con criterio de arquitectura, frontend, UX/UI, diseño visual, accesibilidad, rendimiento, SEO y restauración digital. Detectar problemas, presentar evidencia y recomendaciones fundamentadas. Comunicar oportunidades de mejora antes de implementarlas.

## Metodología y autorizaciones

Seguir el ciclo: Analizar → Evaluar → Proponer → Discutir → Planificar → Aprobar → Implementar → Validar → Documentar.

No avanzar automáticamente entre etapas. Una solicitud o aprobación de análisis no autoriza cambios de código, visuales, instalación, implementación o publicación. Implementar exclusivamente el alcance aprobado. Cada cambio visual debe discutirse, planificarse y aprobarse antes de ejecutarlo. Registrar decisiones y sus límites.

Autorizado actualmente: crear esta estructura local, registrar la documentación e inicializar Git únicamente en poc-astro/. No está autorizada todavía la instalación de Astro o dependencias, la implementación de la POC ni el análisis del sitio original como una nueva etapa. No generar un commit sin una solicitud posterior.

## Estructura y protección de originales

Raíz: /Users/alejandrosilvamonsalve/Documents/Develop/luzinterior

- original/: recursos originales; fuera del repositorio.
- backups/: respaldos; fuera del repositorio.
- poc-astro/: única raíz del repositorio Git local.
- poc-astro/scripts/: scripts específicos del proyecto cuando estén justificados y aprobados.
- poc-astro/docs/: contexto, hoja de ruta, infraestructura, decisiones, auditoría, mejoras UX, tokens, inventario y registro de cambios.

No sobrescribir archivos existentes. No eliminar ni modificar archivos originales. Mantener recursos de referencia y respaldos separados de los recursos transformados de la POC. Antes de descargar contenido o preparar respaldos, acordar alcance y estimar volumen. No incluir respaldos, credenciales o información sensible en Git. No inicializar repositorios en luzinterior/, original/ o backups/.

## Stack de la POC

- Astro con generación estática.
- TypeScript.
- React únicamente con una necesidad justificada de interactividad.
- CSS Grid, Flexbox y CSS Custom Properties.
- pnpm como gestor de dependencias.
- ESLint y Prettier.
- Git local, sin remotos.

Antes de incorporar cualquier dependencia adicional, explicar su justificación técnica, ventajas, desventajas y alternativas, y obtener aprobación. No instalar herramientas o dependencias durante la preparación documental.

Aplicar KISS, YAGNI, DRY y separación de responsabilidades. Mantener una arquitectura mantenible y ampliable sin sobreingeniería. Preferir mecanismos nativos y generación estática cuando satisfagan la necesidad aprobada.

## Herramientas e infraestructura excluidas

Durante la POC: no utilizar GitHub, crear repositorios remotos, configurar GitHub Actions, pipelines CI/CD, despliegues automáticos o servicios cloud innecesarios. No contratar servicios ni publicar el sitio. No utilizar Docker salvo necesidad posterior justificada y aprobada.

GitHub y GitHub Actions se podrán evaluar después de aprobar la POC y ante una necesidad concreta. No confundir esa posibilidad futura con autorización actual. La POC no requiere infraestructura de despliegue remoto.

No modificar producción, DNS o configuraciones remotas. No exponer credenciales. No publicar respaldos en GitHub en ninguna etapa. No operar cPanel, SSH, Node.js App, certificados o servicios remotos sin una autorización específica posterior.

## Antecedentes de infraestructura, no verificados

Información aportada por el usuario: V2Networks Chile; Hosting Inicial - Plan Profesional; dominio principal luzinterior.org; IP compartida 207.210.102.120; directorio de cuenta /home/luzinter; almacenamiento 15 GB y disponibilidad observada 9,82 GB; RAM compartida 1 GB; dominios adicionales 4 de 6; cPanel con Git Version Control, herramientas SSH, Setup Node.js App, Let's Encrypt y JetBackup 5. Dominio luzinterior.cl inscrito en NIC Chile hasta el 12/03/2029 según antecedentes del usuario.

Document root, DNS públicos, permisos efectivos de acceso y vigencia de estos datos siguen pendientes de confirmación. No asumir que las herramientas visibles están habilitadas o autorizadas para uso. Estos antecedentes no definen el despliegue de la POC.

## Validación y documentación

Tras una implementación aprobada, validar según su alcance: conservación de contenido, enlaces, proporciones, móvil/tablet/escritorio, teclado, foco, semántica, contraste, movimiento reducido, reproducción multimedia, rendimiento y SEO. Acordar criterios de aceptación; no presentar inspecciones o pruebas no realizadas como resultados.

Mantener docs/CONTEXT.md, ROADMAP.md, INFRASTRUCTURE.md, DECISIONS.md, AUDIT.md, UX-IMPROVEMENTS.md, DESIGN-TOKENS.md, CONTENT-INVENTORY.md y CHANGELOG.md. Distinguir hechos observados, antecedentes del usuario, inferencias y propuestas pendientes. Registrar permisos y limitaciones. Conservar el historial de decisiones, incluidas las herramientas postergadas.


## Actualización de alcance — evaluación del respaldo (2026-11-20)

Esta sección actualiza el estado inicial de autorización descrito arriba. El usuario autorizó inspeccionar cPanel y evaluar un respaldo selectivo, en modo de solo lectura, y documentar resultados. Se confirmó que ambos dominios Luz Interior comparten /home/luzinter/public_html, con cuatro raíces de otros sitios anidadas. Se identificó una aplicación Joomla en cadenadeoracion/ asociada a luzinter_oracion.

La compresión, descarga, exportación SQL y extracción siguen pendientes de autorización explícita. No crear archivos de respaldo públicamente accesibles ni respaldar la cuenta completa, buzones u otros sitios. Ver docs/BACKUP-PLAN.md para alcance, estimaciones, exclusiones y limitaciones. Las credenciales que pudieran existir en originales deben permanecer en el respaldo privado fuera de Git; no transcribirlas a código de la POC o documentación. No guardar URLs autenticadas con tokens de sesión.


## Autorización de descarga — 2026-11-20

El usuario indicó «ddale cpanel» tras revisar el plan. Queda autorizada la ejecución por cPanel del respaldo selectivo propuesto: siete exclusiones, archivo temporal fuera de todas las raíces web, descarga local, exportación de la base asociada cuando su alcance sea comprobado, SHA-256, extracción segura, inventario y documentación. Esto actualiza los estados de autorización anteriores, que se conservan como historial. No autoriza modificar producción, descargar otros sitios o buzones, eliminar originales, instalar Astro, publicar o iniciar la auditoría de restauración. La limpieza de temporales remotos continúa pendiente de autorización específica.


## Estado de preservación y límite de extracción — 2026-11-20

Se preservaron TAR parcial y SQL, checksums e inventarios en backups/20261120-144155, fuera de Git. La carpeta omitida por cPanel continúa pendiente. No extraer todavía en original/: hay seis rutas con bytes no UTF-8 y seis pares que difieren solo en mayúsculas. Aunque los pares tengan el mismo hash, no deduplicar, recodificar ni renombrar automáticamente. Consultar docs/BACKUP-RESULTS.md y obtener aprobación de la estrategia antes de cambiar esa representación. No eliminar el temporal remoto sin autorización específica. El Prompt 3 no está completo y no habilita avanzar a la auditoría o a la POC.


## Evaluación de acceso existente — 2026-11-20

El usuario autorizó evaluar SSH/SFTP sin cambios de configuración e indicó que no tiene una conexión existente. No hay claves instaladas en cPanel; el puerto estándar 22 no respondió, sin que ello pruebe que SSH esté deshabilitado. Se verificó FTPS explícito con TLS 1.3 y certificado válido en s500.v2nets.com:21 usando una negociación sin credenciales. La recuperación por FTPS y el prompt local de autenticación siguen como propuesta pendiente, detallada en docs/TRANSFER-ACCESS.md. No guardar contraseñas ni enviarlas por chat; no crear cuentas ni desactivar TLS.


## Recuperación selectiva FTPS autorizada — 2026-11-20

El usuario aprobó seguir por FTPS con la cuenta existente y contraseña introducida directamente en Terminal. Se autoriza la utilidad local scripts/recover_luzinterior_ftps.py, sin dependencias adicionales, para recuperar exclusivamente el directorio omitido en un TAR suplementario privado. Usar s500.v2nets.com:21, certificado validado y canales de datos protegidos. No persistir ni solicitar por chat la contraseña. No crear cuentas, modificar producción, renombrar originales, seguir enlaces o extraer en original/. La estrategia de extracción continúa pendiente de aprobación.


## Recuperación FTPS verificada — 2026-11-20

El propietario ejecutó la utilidad en su Terminal y se verificó localmente su resultado sin conocer su contraseña. La carpeta omitida quedó preservada en un TAR suplementario privado, con sus bytes de nombre intactos; contiene únicamente Thumbs.db (102.400 bytes). Este resultado actualiza los estados históricos pendientes de recuperación, sin reescribirlos. TAR inicial, suplemento y SQL conservan sus checksums. El conjunto web inventariado suma 16.741 archivos y 1.602 directorios; hay ocho rutas no UTF-8 y los seis pares con diferencias de mayúsculas ya conocidos. No afirmar integridad exhaustiva contra el servidor: no existe un manifiesto remoto completo independiente. original/ sigue vacío; estrategia de extracción pendiente de aprobación explícita. No modificar, deduplicar ni recodificar automáticamente; no iniciar auditoría o POC ni eliminar el temporal remoto.


## Extracción compatible autorizada — 2026-11-20

El usuario aprobó explícitamente conservar los TAR intactos y preparar la copia compatible con macOS con un mapa reversible de nombres. Queda autorizada su extracción en original/, inicialmente vacío, mediante scripts/extract_compatible_original.py (solo biblioteca estándar). Esta aprobación actualiza los límites históricos que detenían la extracción. Adaptar únicamente la representación de rutas: ocho rutas con bytes no UTF-8 mediante mapeo Latin-1 a Unicode y seis variantes de mayúsculas mediante sufijo determinista; conservar todos los archivos y sus bytes, sin deduplicar ni reescribir enlaces. Registrar nombres originales en base64, correspondencias, metadatos y hashes en backups/ fuera de Git. Aplicar permisos locales privados de solo lectura como copia de referencia; los metadatos originales quedan registrados. Validar hashes, inventario y TAR sin ejecutar contenido antiguo ni importar SQL. La aprobación no incluye auditoría de restauración, Astro, dependencias, commits, servicios remotos o limpieza remota.


## Estado vigente: extracción compatible verificada — 2026-11-20

original/ ya no está vacío: contiene la referencia compatible aprobada y privada de solo lectura (16.741 archivos, 1.602 directorios). Se adaptaron 14 rutas sin modificar bytes de contenido ni deduplicar; nombres originales, metadatos y correspondencias están en el mapa privado reversible. TAR inicial, suplemento y SQL permanecen intactos. Consultar docs/EXTRACTION.md y BACKUP-RESULTS.md: sus estados vigentes sustituyen los pendientes históricos. La fase local del Prompt 3 queda completada con límites documentados de exhaustividad remota y representación. No modificar la referencia; usar otra copia para cualquier transformación posteriormente aprobada. La auditoría, instalación de Astro, POC, commits y limpieza remota siguen sin autorizar.


## Temporal remoto retirado de su ubicación original — 2026-11-20

El usuario autorizó «limpiar temporal». Mediante la acción normal recuperable del Administrador de archivos de cPanel se trasladó exclusivamente /home/luzinter/luzinterior-original-20261120-144155.tar.gz a la papelera privada /home/luzinter/.trash/. Se comprobó cero coincidencias en el listado de home y la presencia del nombre exacto en la papelera (233,83 MB). No se marcó la eliminación permanente ni se vació la papelera. Por tanto, el archivo sigue siendo recuperable y todavía ocupa cuota: no afirmar liberación de espacio ni eliminación definitiva. Respaldos locales, referencia original/ y archivos web de producción no fueron modificados.

El informe privado REMOTE-TEMP-CLEANUP-20261120.json registra la operación. El Prompt 3 está completado en su alcance local bajo la representación compatible aprobada y sus límites documentados. La purga definitiva no se realizó; requeriría confirmación específica al ejecutar esa acción irreversible. Esta limpieza no autoriza auditoría o implementación.


## Alcance aprobado para la POC — 2026-12-02

El usuario aprobó las fases de análisis, evidencia y documentación, y luego aprobó el alcance de implementación: entrada, bienvenida, portal principal y una página de Oraciones. La POC es local y estática. Preservar identidad y contenido seleccionado; navegación responsive; sin audio automático; retirar dependencia de Flash. Joomla, formularios y pagos quedan fuera de esta primera muestra. Las capturas renderizadas del original siguen pendientes porque el navegador bloqueó file:; no eludir esa política ni presentar juicios visuales no verificados como evidencia.

El usuario aprobó preparar el entorno e instalar Astro, TypeScript, ESLint y Prettier. También aprobó prettier-plugin-astro, @astrojs/check y eslint-plugin-astro, aun cuando este último se declara experimental. Node 26.14.0, pnpm 12.25.1 y Git 2.50.1 observados el 2026-12-02. Mantener todas las dependencias locales a poc-astro/. Sin React, publicación, remotos, Docker, CI/CD, cambios de producción ni commits.


## Estado vigente de las POC — 2026-12-05

La prohibición inicial de publicar fue actualizada por autorización explícita del usuario: la restauración conservadora de cuatro páginas se publicó en `poc.luzinterior.org`, en una raíz separada del sitio principal. Posteriormente se exploró una variante moderna local; el usuario la descartó por completo el 2026-12-05 y aclaró que al cliente le gustó la POC original de restauración conservadora. Se retiraron las rutas y recursos exclusivos de la variante moderna. Continuar únicamente por la línea tradicional de restauración, preservando la identidad original y corrigiendo sus defectos técnicos y visuales según las aprobaciones específicas. El repositorio continúa sin remoto ni commits solicitados.

## Ubicación de la música en las restauraciones

Colocar el reproductor centrado en la cabecera de cada página con audio, después del título o la imagen de cabecera y antes del contenido de lectura. Mantener los controles manuales y una etiqueta accesible.

El 14 de diciembre de 2026 el usuario aprobó guardar una preferencia global de música en el navegador. La primera reproducción parte de una acción del visitante. Después se intenta reproducir la pista de cada página cuando el navegador lo permita y se conserva la opción de activar o silenciar.

## Avisos en páginas restauradas

Evitar avisos visibles sobre el estado de la migración o sobre qué enlaces todavía abren el sitio original. Registrar los pendientes de migración en la documentación del proyecto.
