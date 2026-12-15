# Auditoría técnica y visual — Luz Interior

**Fecha:** 2 de diciembre de 2026 · **Fuente:** original/ · **Método:** lectura estática.

## Alcance y límites

Se analizó la copia local sin ejecutar PHP, JavaScript, Flash, audio/video ni SQL. El censo cubre HTML fuera de cadenadeoracion/ y de directorios _vti; Joomla se contabilizó por separado.

El navegador bloqueó el protocolo file: al intentar abrir páginas locales. No se eludió esa política; no hay capturas renderizadas. Por ello no se certifican conclusiones visuales sobre alineación, proporciones, deformación, legibilidad sobre texturas ni contraste. Quedan pendientes capturas 1920×1080, 1440×900, 768×1024 y 390×844; ver CAPTURAS-PENDIENTES.md.

La extracción adaptó 14 rutas y no reescribió enlaces. Las referencias no resueltas se deben comparar con el mapa privado; los conteos brutos son candidatos, no enlaces rotos confirmados. No hay un manifiesto remoto completo independiente.

## Resumen

- 16.741 archivos y 1.602 directorios.
- 2.927 HTML/HTM; 1.438 dentro de cadenadeoracion/.
- Fuera de Joomla y de _vti: 825 páginas HTML y 8.569 archivos.
- Recorrido observado: index.htm → bienvenida.html → luzinterior.htm, con navegación temática en esta última.
- La identidad usa fondos, texturas, imágenes, símbolos, GIF y variaciones de color por sección. Deben conservarse como referencias, no uniformarse automáticamente.
- La copia combina HTML antiguo, tablas, scripts, multimedia, PHP y una aplicación Joomla separada.

## Hallazgos priorizados

| ID   | Gravedad             | Evidencia                                                                                                             | Impacto                                              | Esfuerzo y recomendación                                                                               |
| ---- | -------------------- | --------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| A-01 | Alta                 | 767/825 páginas contienen patrones de reproducción automática o bgsound; index.htm incluye AUTOSTART.                 | Sonido inesperado, accesibilidad y consumo de datos. | Bajo–medio; hacer la música opcional y accesible.                                                      |
| A-02 | Alta                 | 685/825 páginas no declaran viewport; index.htm contiene Flash 980×598.                                               | Riesgo móvil de desbordamiento y lectura incómoda.   | Medio; diseño responsive por familias y validar cuatro tamaños.                                        |
| A-03 | Alta                 | Flash aparece en 20 páginas y 20 SWF fuera de Joomla.                                                                 | Puede impedir acceso en navegadores actuales.        | Medio; sustituir función por tecnología compatible, previa aprobación visual.                          |
| A-04 | Alta                 | 16.505/17.286 imágenes carecen de alt; 155 lo dejan vacío, 626 tienen texto.                                          | Contexto insuficiente para lector de pantalla.       | Medio–alto; distinguir imágenes informativas y decorativas.                                            |
| A-05 | Media, por confirmar | 2.149 pares página–ruta sin coincidencia local en 318 páginas.                                                        | Posibles recursos o páginas faltantes.               | Medio; cotejar mapa, diferencias de mayúsculas y sitios excluidos. No contar como errores definitivos. |
| A-06 | Media                | 6 páginas sin title; 40 sin description; 91 títulos repetidos; viewport en 140/825.                                   | Orientación, vista previa y adaptación móvil.        | Bajo–medio; mejorar metadatos y viewport en páginas prioritarias.                                      |
| A-07 | Media                | 17.036 etiquetas table, scripts inline en 810 páginas, solo 6 CSS y 6 JS fuera de Joomla.                             | Mantenimiento y consistencia difíciles.              | Alto; separar contenido, semántica y estilos gradualmente.                                             |
| A-08 | Media                | 595 páginas sin charset; 143 Windows-1252, 87 ISO-8859-1 y 1 UTF-8.                                                   | Tildes/caracteres pueden alterarse en conversiones.  | Medio; determinar codificación por archivo y validar UTF-8.                                            |
| A-09 | Media                | 372 WAV, 50 MIDI, 2 MP3 y 20 SWF fuera de Joomla; musica/ ocupa 67.004.645 bytes.                                     | Cargas pesadas y formatos de soporte desigual.       | Medio–alto; controles a demanda y evaluar compresión sin tocar originales.                             |
| A-10 | Media                | cadenadeoracion/: 7.212 archivos, 1.881 PHP y 1.438 HTML; base asociada documentada de 54 tablas.                     | Aplicación dinámica con alcance distinto.            | Alto; mantener separada. No ejecutar ni importar en esta POC.                                          |
| A-11 | Media                | 9 formularios fuera de Joomla; varios apuntan a PHP o PayPal.                                                         | La POC estática no reproduce envíos o pagos.         | Medio–alto; decidir el alcance por flujo, sin enviar formularios.                                      |
| A-12 | Baja–media           | Recursos externos de publicidad, traducción y contadores; pagead2.googlesyndication.com aparece en 1.493 referencias. | Solicitudes adicionales y dependencias externas.     | Bajo–medio; revisar necesidad y privacidad.                                                            |

## Evidencia de páginas representativas

| Página              | Evidencia técnica                                                                                                  | Pendiente visual                               |
| ------------------- | ------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------- |
| index.htm           | Fondo #003300, tabla de 750 px, Flash 980×598, audio automático.                                                   | Si la intro oculta o demora el acceso.         |
| bienvenida.html     | 16 tablas, 39 imágenes sin alt, fondos y audio.                                                                    | Jerarquía y legibilidad sobre texturas.        |
| luzinterior.htm     | 49 tablas, 38 imágenes (35 sin alt), 51 enlaces; declara cuatro hojas responsive que no aparecen en la raíz local. | Confirmar rutas y revisar navegación/columnas. |
| index_oraciones.htm | #5F9FC5 con textura, 22 tablas, 72 enlaces y audio.                                                                | Agrupación y legibilidad.                      |
| index_tarea.html    | #988033, 32 tablas, 71 imágenes, 63 enlaces y audio.                                                               | Jerarquía y recorrido.                         |
| index_mantram.htm   | #B85B20, 23 tablas, 22 imágenes, bgsound; fdopral1.jpg no coincide localmente.                                     | Fondo y orientación entre prácticas.           |
| index_sanacion.htm  | SWF 750×440.                                                                                                       | Si la película contiene información esencial.  |

## Identidad y problemas

Preservar como referencias: texturas, fondos, símbolos, imágenes, botones gráficos, contenido y gamas verdes, violetas, azules, doradas y cálidas.

Corregir solo con aprobación: autoplay, Flash, layouts rígidos, ausencia de viewport/alt, referencias potencialmente faltantes, codificaciones mixtas y navegación densa. No se concluye que imágenes estén deformadas ni que contrastes/alineaciones se vean mal sin render.

## Siguientes acciones

Completar capturas, cotejar las rutas candidatas contra el mapa privado y discutir priorización antes de wireframes o código.
