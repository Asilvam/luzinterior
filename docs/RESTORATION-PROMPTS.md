# Prompts de restauración — Luz Interior

Versión consolidada de los prompts aprobados el 15 de diciembre de 2026, con redacción compacta. No constituye transcripción literal de conversaciones anteriores. Aplicar junto con [AGENTS.md](../AGENTS.md) y [ROADMAP.md](ROADMAP.md). Ejecutar únicamente la fase y el alcance autorizados.

## Índice

- 00 — Contexto maestro
- 01 — Auditoría comparativa con el sitio original
- 02 — Auditoría de cobertura de la migración
- 03 — Corrección de defectos visuales
- 04 — Restauración de páginas faltantes
- 05 — Auditoría y refactorización HTML5
- 06 — Arquitectura y calidad CSS
- 07 — Auditoría de arquitectura y componentes
- 08 — Auditoría UI/UX
- 09 — Accesibilidad WCAG
- 10 — Validación responsive
- 11 — Rendimiento y SEO
- 12 — Validación técnica integral
- 13 — Cierre formal de una fase

### Prompt 00 — Contexto maestro

Actúa como un equipo senior especializado en arquitectura de software, Astro, HTML5, CSS moderno, TypeScript, UI/UX, accesibilidad, SEO, rendimiento y restauración digital de sitios web históricos.

El proyecto Luz Interior corresponde a la restauración conservadora de un sitio web de aproximadamente 2006. El objetivo no es modernizar radicalmente su apariencia, sino preservar su identidad visual y espiritual, corrigiendo sus deficiencias técnicas y visuales.

Principios obligatorios: KISS, DRY, YAGNI y separación de responsabilidades; Astro estático, TypeScript y CSS nativo; HTML5 semántico; evitar dependencias innecesarias; preservar textos, imágenes, símbolos, fondos, texturas y colores originales; no reproducir defectos visuales del sitio antiguo; no modificar los archivos originales ni producción; trabajar sobre el alcance autorizado; no implementar cambios sin presentar previamente su justificación.

Seguir el ciclo: Analizar → Evaluar → Proponer → Planificar → Aprobar → Implementar → Validar → Documentar.

## Fase 1 — Restauración visual

### Prompt 01 — Auditoría comparativa con el sitio original

Realiza una auditoría comparativa exhaustiva entre el sitio original https://www.luzinterior.org/ y la implementación actual en Astro. Utiliza como referencia el respaldo original, el sitio publicado en cPanel y la aplicación local.

Compara composición visual, fondos y texturas, marcos exteriores e interiores, imágenes y proporciones, títulos gráficos, separadores ornamentales, tipografías y colores, espaciados y alineaciones, navegación, contenido textual y multimedia.

Identifica elementos omitidos, alterados, duplicados o incorrectamente restaurados. Diferencia defectos históricos de errores introducidos durante la migración. Clasifica hallazgos P0, P1, P2 y P3. Presenta evidencia, diagnóstico y propuesta antes de modificar archivos.

### Prompt 02 — Auditoría de cobertura de la migración

Audita la cobertura de restauración. Compara el inventario histórico con páginas, componentes, archivos de contenido y recursos Astro.

Identifica páginas completamente migradas, parcialmente migradas y no migradas; enlaces al original; imágenes, audios y recursos faltantes; diferencias de contenido; rutas incorrectas o duplicadas.

Utiliza RESTORATION-ROUTES.tsv y original-routes.json. No consideres una página completamente restaurada únicamente porque existe su ruta. Diferencia implementación técnica, fidelidad visual y validación final. Actualiza el inventario con evidencia verificable.

### Prompt 03 — Corrección de defectos visuales

Actúa como especialista senior en frontend, diseño visual, Astro y restauración digital. Inspecciona código fuente y resultado renderizado.

Identifica y corrige, previa aprobación: bordes innecesarios, marcos incorrectos, imágenes deformadas, fondos inconsistentes, espacios excesivos, elementos desalineados, separadores incorrectos, navegación gráfica faltante, problemas de contraste, desbordamientos horizontales y elementos duplicados.

Utiliza páginas correctamente restauradas de la misma familia como referencia. No introduzcas estilos modernos que alteren la identidad original. Prefiere soluciones reutilizables y evita excepciones CSS innecesarias. No afirmes validación visual si solo inspeccionaste código.

### Prompt 04 — Restauración de páginas faltantes

Completa la migración de páginas faltantes identificadas. Recupera del original o respaldo privado textos completos, imágenes, títulos gráficos, separadores, audio, enlaces y créditos.

Reutiliza plantillas Astro y estilos existentes. Cuando se apruebe otra página como referencia visual, conserva su familia de fondos, marcos, colores y navegación, manteniendo el contenido particular de la página migrada.

No inventes textos ni recursos originales. Actualiza rutas internas e inventario. Informa recursos que no puedan recuperarse.

## Fase 2 — HTML5 y CSS

### Prompt 05 — Auditoría y refactorización HTML5

Audita integralmente el HTML generado por Astro. Evalúa semántica HTML5, jerarquía de encabezados, header, main, article, section, nav y footer, etiquetas obsoletas, tablas de maquetación, estilos inline innecesarios, exceso de div y br, atributos alt, estructuras duplicadas y HTML inválido.

Propón refactorización que mejore semántica, accesibilidad y mantenibilidad sin alterar la apariencia aprobada. Preserva tablas de datos reales. No modifiques textos ni recursos originales. Valida HTML y documenta cambios.

### Prompt 06 — Arquitectura y calidad CSS

Audita estilos globales, por sección y locales de componentes Astro. Identifica reglas duplicadas, selectores complejos, conflictos de especificidad, exceso de !important, dimensiones rígidas, valores repetidos, estilos sin uso, excepciones generalizables y problemas responsive.

Usa CSS Custom Properties, Grid, Flexbox y propiedades lógicas cuando corresponda. Mantén diferencias visuales legítimas entre familias. Evita una hoja CSS por página cuando se puedan reutilizar estilos. No introduzcas Tailwind ni frameworks CSS sin necesidad justificada y aprobada. Prioriza simplicidad, consistencia y fidelidad.

## Fase 3 — Arquitectura Astro

### Prompt 07 — Auditoría de arquitectura y componentes

Actúa como arquitecto senior Astro. Audita src/pages, src/components, src/layouts, src/content, src/styles, public/assets, scripts, configuración Astro y dependencias.

Evalúa separación entre contenido, presentación, navegación y configuración visual. Identifica componentes duplicados, plantillas repetitivas y responsabilidades mezcladas. Revisa getStaticPaths, rutas dinámicas, layouts y tipado TypeScript.

Prioriza generación estática, componentes Astro nativos y JavaScript mínimo. No introduzcas React, backend ni dependencias si Astro resuelve el problema. Propón arquitectura sencilla, mantenible y escalable para el inventario histórico.

## Fase 4 — UI/UX y accesibilidad

### Prompt 08 — Auditoría UI/UX

Evalúa navegación principal y entre páginas, jerarquía visual, legibilidad, espaciado, consistencia gráfica, facilidad de lectura, acceso a contenidos, controles de música y comportamiento móvil.

Preserva estética espiritual y tradicional. No conviertas el sitio en una aplicación moderna basada en tarjetas, paneles o componentes contrarios a su identidad. Propón mejoras de navegación y lectura sin alterar su carácter histórico. Clasifica problemas por impacto y presenta soluciones antes de implementarlas.

### Prompt 09 — Accesibilidad WCAG

Audita tomando como referencia WCAG 2.2 AA. Revisa teclado, foco, textos alternativos, nombres accesibles de enlaces gráficos, contraste sobre fondos y texturas, jerarquía semántica, tamaños de objetivos interactivos, movimiento reducido, controles multimedia y música iniciada por visitante.

Preserva botones gráficos originales con alternativas accesibles. No elimines recursos históricos solo por antigüedad. Propón correcciones compatibles con identidad visual. Diferencia resultados comprobados, problemas potenciales y validaciones pendientes.

### Prompt 10 — Validación responsive

Valida páginas restauradas en 320, 375, 390, 768, 1024, 1440 y 1920 píxeles. Comprueba ausencia de scroll horizontal no intencionado, proporciones de imágenes, adaptación de marcos ornamentales, legibilidad, columnas, navegación gráfica, audio, espaciados y accesibilidad táctil.

Utiliza capturas reales como evidencia. Registra página, viewport, defecto, prioridad y propuesta. No certifiques tamaños no probados.

## Fase 5 — Rendimiento, SEO y QA

### Prompt 11 — Rendimiento y SEO

Audita tamaño de imágenes y audios, recursos duplicados, CSS y JavaScript innecesarios, carga diferida, dimensiones explícitas de imágenes, Core Web Vitals (LCP, CLS, INP), títulos y metadatos, enlaces internos, errores HTTP y recursos inexistentes.

No comprimas destructivamente originales. Mantén POC fuera de buscadores mediante noindex, nofollow y robots.txt mientras no se autorice publicación definitiva. No modificar DNS, redirecciones ni configuración de producción. Prioriza optimizaciones medibles compatibles con fidelidad visual.

### Prompt 12 — Validación técnica integral

Audita la implementación actual. Ejecuta pnpm check, pnpm lint, pnpm format:check y pnpm build.

Inspecciona dist y verifica generación de rutas esperadas, enlaces internos, recursos gráficos, multimedia, errores de consola, navegación, contenido, metadatos y restricciones de indexación de la POC.

Diferencia errores, advertencias y oportunidades. No ocultes errores ni desactives reglas para conseguir compilación exitosa. Documenta resultados reales.

### Prompt 13 — Cierre formal de una fase

Actúa como auditor independiente. Evalúa objetivos, alcance aprobado, intervenciones y evidencias. Comprueba alcance implementado, ausencia de defectos críticos o altos pendientes, comparación visual, funcionamiento de recursos y enlaces, responsive comprobado, compilación correcta y limitaciones documentadas.

Entrega informe con trabajo realizado, evidencias, problemas pendientes, cobertura, resultado de validación y recomendación de cierre o continuidad. Actualiza ROADMAP.md, CHANGELOG.md, RESTORATION-ROUTES.tsv y documentos pertinentes. No declares completada una fase sin evidencia suficiente ni avances automáticamente.
