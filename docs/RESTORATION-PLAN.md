# Restauración completa · Etapa 1

El punto de partida es la POC conservadora. Se analizaron 824 rutas HTML/HTM del respaldo local, excluyendo Joomla y directorios _vti. De ellas, 702 se alcanzan siguiendo enlaces HTML desde las entradas históricas de la POC. Se identificaron 2 copias adicionales por igualdad exacta de bytes y 213 pares página–destino HTML que requieren verificación.

[Inventario por ruta](RESTORATION-ROUTES.tsv)

| Orden | Rutas | Esfuerzo inicial |
| --- | ---: | --- |
| 0 · POC | 4 | 4–8 h |
| 1 · Oraciones y Tarea Personal | 174 | 24–45 h |
| 2 · Biblioteca temática | 451 | 80–160 h |
| 3 · Calendario y ediciones | 73 | 12–30 h |
| Revisión | 122 | 12–30 h |

El esfuerzo corresponde a plantillas reutilizables, migración y revisión por lotes. Reestimar después de medir el primer piloto. Joomla, formularios, pagos, redirecciones en producción y trabajo manual extenso sobre audio o Flash requieren estimación propia.

## Cómo interpretar el inventario

- Los lotes son preliminares y se asignan por alcance en el grafo, patrones de ruta y coincidencias exactas. Conviene cotejar los casos ambiguos con el menú y el contenido antes de migrar.
- Una ruta no alcanzada puede seguir vigente por enlace externo o acceso directo. Se mantiene en revisión.
- Los enlaces señalados se compararon con nombres exactos del respaldo. Revisar el mapa de extracción, mayúsculas y destinos históricos antes de declarar un enlace roto. La auditoría previa incluye también recursos, una métrica distinta.
- La coincidencia exacta de bytes no basta para elegir la URL pública ni detecta páginas casi iguales. Conservar la correspondencia entre rutas.
- El análisis es local. No mide tráfico ni vigencia pública y los conteos son de archivos, no de páginas confirmadas para publicación.

## Primer piloto

Acordar un índice de Oraciones, una oración con multimedia y una página de Tarea Personal. Validar fidelidad del texto y las imágenes, acentos, lectura móvil, navegación y reproducción de audio manual. Medir el tiempo de migración antes de ampliar el lote. La implementación del piloto requiere una aprobación aparte.
