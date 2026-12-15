# Registro de cambios

## 2026-12-15 — Restauración y documentación

- Ajustes de audio, grids de imágenes, cabecera, Bienvenida, Portal y adornos de Cristianismo.
- Elementales recupera navegación gráfica, marco, texturas Candado y separador dorado; cuatro oraciones hijas pendientes.
- Tarea Personal recupera separadores, estrellas y composición dorada de dos columnas.
- Workflow FTPS configurado, bloqueado por facturación. Publicación manual probada por propietario.
- Documentación vigente simplificada y antecedentes archivados; QA integral pendiente.

## 2026-12-14 — Preferencia de música

- La música se activa con una acción del visitante. La preferencia se guarda en el navegador y se aplica al reproductor de cada página. Si se bloquea la reproducción automática, el botón permite iniciarla manualmente. Silenciar detiene la música y conserva el estado al navegar.

## 2026-12-14 — Marcos interiores de Oraciones

- Se restituyeron los marcos de portada en 31 ilustraciones y los marcos interiores en 58 páginas, además del índice y el Salmo 91. La asignación se comprobó contra las tablas decorativas del HTML original. Se conservaron por separado las variantes doradas y azules.
- El título, el reproductor y el acceso al original quedan encima del marco de lectura. Los adornos sueltos conservan su tratamiento gráfico.

## 2026-12-14 — Composición de La Gran Invocación

- El cartel conserva su posición encima del título y recupera el marco dorado. El separador gráfico sigue al título. La introducción aprovecha el espacio que ocupaban los dos anuncios laterales del original.

## 2026-12-14 — Marcos y fondos de Tarea Personal y Oraciones

- Las 29 lecturas doradas recuperan el marco de lectura, el texto centrado y el directorio inferior separado. El reproductor sigue arriba, junto al acceso al original.
- Se recuperan texturas interiores por lectura en 26 páginas de Tarea Personal, incluida «Cristianismo». En algunas se ajustó el contraste sobre el fondo original. La textura animada de «Concepto de Dios» se usa en versión fija.
- En Oraciones se recupera el centrado en 58 páginas con ese patrón en el respaldo. El texto corrido con alineaciones mixtas conserva una lectura alineada al inicio.
- En «Mahatma Ghandi» se usó una textura verificada de la misma composición porque falta la capa más interna. Las texturas referenciadas por «El Tetragrammaton» y «Cadena de Oración por las víctimas de terremotos» no están en el respaldo y siguen pendientes.

## 2026-12-14 — Composición original de Bienvenida

- Bienvenida recupera el borde de rombos, el relieve verde, los filetes y la textura dorada continua. Restituye el orden de «FIAT LUX», los separadores solares y el texto centrado, con márgenes adaptables y una versión estática del sol para la preferencia de movimiento reducido.

## 2026-12-02 — Auditoría estática

- Censo y análisis estático de solo lectura; Joomla contabilizado por separado.
- Actualizados history/AUDIT.md, DESIGN-TOKENS.md, history/CONTENT-INVENTORY.md y UX-IMPROVEMENTS.md; creado history/SITEMAP.md.
- history/CAPTURAS-PENDIENTES.md documenta que el navegador bloqueó file:; no se eludió esa política.
- No se ejecutó código, PHP, Flash, multimedia o SQL. original/ quedó intacto y la POC no se implementó.

## 2026-12-02 — POC local aprobada

- Aprobado alcance de cuatro vistas locales: entrada, bienvenida, portal y Oraciones.
- Dependencias Astro, TypeScript, ESLint, Prettier y plugins de Astro aprobados.
- Recursos seleccionados se copian sin transformación a public/assets; original/ no se modifica.

## 2026-12-02 — Primera POC implementada y validada

- Creadas las páginas estáticas de entrada, bienvenida, portal y Oraciones, con navegación y estilos responsivos.
- Copiados 11 recursos seleccionados; SHA-256 confirmó que los bytes de cada copia coinciden con los originales. original/ quedó intacto.
- No hay autoplay, Flash, formularios, pagos ni conexión a fuentes externas. Se usan tipografías de sistema para mantener la ejecución local.
- Configurados ESLint, Prettier y los comandos pnpm. TypeScript queda en 6.0.3 porque la versión de Astro instalada no admite TypeScript 7 en astro check.
- Validación: astro check (0 errores/avisos), ESLint OK, Prettier OK y build estático OK (4 páginas). No se ejecutaron pruebas automatizadas.
- La composición visual no se verificó con capturas renderizadas; la revisión manual de la POC queda pendiente. Sin commit ni cambios remotos.

## 2026-12-04 — Restauración visual de la POC

- La página de bienvenida vuelve a usar el encabezado, fondos, bordes y botón de entrada originales, sin estirar el encabezado por encima de su resolución nativa.
- Recuperado el texto de bienvenida completo desde el respaldo local; agrupado en secciones de lectura sin resumir ni reescribir sus ideas. Dos palabras partidas por marcas HTML antiguas se reunieron para lectura normal.
- Conservada la imagen de la cita y el audio original con reproducción únicamente manual. Entrada y navegación de temas ajustadas a la familia visual del sitio.
- No se modificaron original/, respaldos, producción o servicios remotos.

## 2026-12-04 — Restauración visual de las cuatro páginas de la POC

- La portada vuelve al fondo verde y al marco dorado de entrada. Reemplaza el contenido Flash original por una imagen y un enlace funcional a Bienvenida.
- Bienvenida conserva el encabezado, los fondos y el texto extraído del respaldo; el audio requiere una acción expresa del visitante.
- El portal Luz Interior recupera la composición violeta continua, la franja superior, dos candelabros, los títulos gráficos, el loto, la Gran Invocación completa y el directorio de temas en una columna.
- Oraciones recupera la portada, el pasaje completo de Mateo 6, 5–8 y el índice largo de enlaces en el orden del original.
- Se copiaron diez recursos gráficos desde original/ a public/assets/ sin alterar la referencia. Los temas y oraciones fuera de estas cuatro páginas enlazan al sitio original. La restauración de esos destinos queda fuera del alcance de la POC.
- Validación local: Astro check y build sin errores; ESLint y Prettier correctos; inspección visual en escritorio y móvil (390 × 844). No se publicó ni modificó producción.

## 2026-12-04 — Legibilidad de Bienvenida antes de publicar

- Se corrigió el texto oscuro colocado sobre una textura dorada irregular: el original usaba texto crema (#FFFFCC) sobre marrón (#A77F39).
- La POC conserva ese carácter con texto crema sobre un panel marrón más oscuro (#704719), que ofrece una relación de contraste calculada de 7,84:1 para texto normal.
- Se mantuvieron el marco, la textura exterior, la imagen principal y el contenido. El paquete de vista previa se recompiló antes de subirlo.

## 2026-12-05 — Legibilidad de Oraciones antes de publicar

- El pasaje de Mateo se mostraba oscuro sobre la textura azul oscura bkgtilefondo.jpg; esa combinación reducía la legibilidad.
- Se recuperó la textura azul clara bkgcadena.jpg utilizada detrás del contenido en la página original y el color de texto original #141826. La textura oscura se conserva como recurso de referencia local, sin eliminarla.
- Se reconstruyó el paquete estático de vista previa. La publicación sigue pendiente de acceso a cPanel.

## 2026-12-05 — Publicación de la vista previa

- Creado `poc.luzinterior.org` con raíz independiente; build estático cargado y extraído allí mediante cPanel.
- Verificadas por HTTPS las cuatro páginas, recursos gráficos, CSS y directiva `noindex, nofollow`.
- Paquete ZIP retirado de la raíz pública y conservado en el home privado de la cuenta. Sitio principal sin cambios.

## 2026-12-05 — Variante moderna local

- Por solicitud expresa del usuario se creó una segunda POC en `/moderna/` con portada, Bienvenida, Portal y Oraciones. La restauración conservadora publicada permanece como referencia.
- Diseño editorial responsive con verde y dorado de la entrada, violeta del portal y azul de Oraciones; reutiliza imágenes y contenidos seleccionados del sitio original. Bienvenida conserva el texto completo y el audio manual; Portal conserva la Gran Invocación y el directorio; Oraciones conserva Mateo 6, 5–8 y el índice.
- Sin dependencias nuevas, React, Flash ni audio automático. Las rutas externas no restauradas siguen en el sitio original. La variante moderna no se publicó.
- Verificación local: `pnpm format:check`, `pnpm build` y `pnpm lint` correctos; Astro check sin errores, avisos ni pistas. Inspección visual de cuatro vistas en escritorio y comprobación de ausencia de desbordamiento horizontal a 390 px.

## 2026-12-05 — Iconografía egipcia en la variante moderna

- Se sustituyó la estrella del encabezado por el sol alado original. Se añadieron frisos egipcios y se cambió la imagen del Portal por la escena original de Isis y Maat.
- La portada incorpora una ilustración nueva de Bastet con un gato, Horus y Anubis; la imagen se carga de forma diferida. Se retiró el símbolo genérico del cierre.
- Las nuevas piezas están en `public/assets/egyptian/`; `original/` no se modificó.
- Verificación local: `pnpm format`, `pnpm build` y `pnpm lint` correctos. Las imágenes cargan en navegador y la portada no presenta desbordamiento horizontal a 390 px. El usuario aclaró que al cliente le gustó la POC original de restauración conservadora; en ese momento, la variante moderna seguía local y en evaluación.

## 2026-12-05 — Retiro de la variante moderna

- Por instrucción expresa del usuario se retiraron las cuatro rutas `/moderna/`, su plantilla, su CSS y sus tres recursos gráficos exclusivos.
- La POC conservadora sigue como única línea activa de restauración. La versión publicada y el respaldo original permanecen intactos.

## 2026-12-07 — Piloto conservador

- El índice de Oraciones enlaza al Salmo 91 restaurado, con imagen y audio WAV del respaldo y controles manuales.
- El Portal enlaza al artículo de Tarea Personal sobre el saludo Namasté. Se recuperaron el texto y el fondo. La ilustración namaste.jpg referenciada en el original no está en el respaldo local.
- Astro compiló seis páginas sin diagnósticos. Se verificaron los enlaces en HTML generado, el recurso WAV y la ausencia de reproducción automática. Astro genera las rutas históricas como directorios index.html. Quedan pendientes la revisión visual en móvil, la reproducción en navegador y la validación de las URL en el hosting antes de publicar.
