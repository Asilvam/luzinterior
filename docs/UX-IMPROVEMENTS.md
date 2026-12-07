# Propuestas UX — Luz Interior

**Estado:** propuestas para discusión; ninguna implementada ni aprobada como diseño. Falta inspección renderizada.

| Prioridad | Propuesta                                                     | Evidencia y beneficio                                                                                          | Esfuerzo   |
| --------- | ------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ---------- |
| 1         | Acceso al contenido sin Flash ni sonido automático.           | index.htm tiene SWF 980×598 y audio automático; 767 páginas muestran autoplay. Mejora control y accesibilidad. | Medio      |
| 2         | Navegación temática responsive.                               | 685/825 sin viewport; luzinterior.htm tiene 49 tablas y muchos enlaces. Mejora recorrido móvil.                | Medio–alto |
| 3         | Alt en imágenes informativas; alt vacío solo para decoración. | 16.505/17.286 imágenes sin atributo. Mejora lectura asistiva.                                                  | Medio–alto |
| 4         | Componentes por familia visual, basados en capturas.          | Colores, fondos y fuentes varían por sección. Da coherencia sin borrar identidad.                              | Medio      |
| 5         | Corregir rutas tras cotejar equivalencias.                    | 2.149 pares página–ruta sin coincidencia bruta; 14 rutas adaptadas. Evita recursos perdidos.                   | Medio      |
| 6         | Metadatos y jerarquía semántica por páginas prioritarias.     | 6 sin título, 40 sin descripción, 91 valores de título repetidos.                                              | Bajo–medio |
| 7         | Multimedia con controles y a demanda.                         | 20 páginas citan Flash y hay cientos de audios.                                                                | Medio      |
| 8         | Revisar cada formulario como flujo independiente.             | 9 formularios PHP/PayPal fuera de Joomla. Evita perder funciones o enviar datos sin acuerdo.                   | Medio–alto |

## Revisión visual necesaria

Capturar index.htm, bienvenida.html, luzinterior.htm, index_oraciones.htm, index_tarea.html e index_sanacion.htm en escritorio, notebook, tablet y celular. Evaluar textura, proporciones, recortes, márgenes, jerarquía, contraste real, foco y movimiento. No inferir defectos visuales solo desde el HTML.

## Recomendación

Tras las capturas, acordar una primera POC de bienvenida, portal y una página temática. Mantener Joomla, formularios, pagos y dinámica fuera del primer corte hasta acordar su alcance.
