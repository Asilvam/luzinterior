# Registro de decisiones

Las decisiones se conservan con su evolución; una propuesta no equivale a autorización.

| ID    | Decisión                                                                          | Origen / estado                                               |
| ----- | --------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| D-001 | Estrategia A: restauración conservadora que preserva identidad y corrige defectos | Contexto maestro, vigente                                     |
| D-002 | Proyecto separado de Amonra                                                       | Contexto maestro, vigente                                     |
| D-003 | Ciclo con aprobación explícita; sin avance automático entre etapas                | Contexto maestro y 01.1, vigente                              |
| D-004 | Astro estático, TypeScript, CSS nativo; React solo si se justifica                | Actualización 01.1, vigente; instalación pendiente            |
| D-005 | pnpm; ESLint y Prettier; justificar dependencias adicionales                      | Actualización 01.1, vigente                                   |
| D-006 | Git local exclusivamente; GitHub y Actions postergados                            | 01.1 actualiza la consideración inicial de GitHub; histórica; sustituida por D-041    |
| D-007 | Sin despliegue, cloud adicional, CI/CD ni Docker durante la POC                   | Actualización 01.1, histórica; sustituida parcialmente por D-041                                   |
| D-008 | original/ y backups/ fuera del repositorio; Git solo en poc-astro/                | Preparación local aprobada 2026-11-20                         |
| D-009 | Crear estructura y documentación sin sobrescribir ni instalar herramientas        | Aprobación explícita del usuario 2026-11-20                   |
| D-010 | No crear un commit inicial, instalar Astro ni iniciar auditoría por implicación   | Límite del alcance de preparación; pendientes de autorización |

No hay decisiones visuales concretas aprobadas ni diseño de despliegue. Node activo 24.22.2 se registra como observación; su compatibilidad con las versiones futuras elegidas se comprobará al planificar la instalación.

## Evaluación del respaldo — 2026-11-20

- D-011: autorizada la inspección de solo lectura de cPanel y la evaluación/documentación del respaldo; actualiza el límite de análisis de D-010, sin autorizar descarga o implementación.
- D-012: no descargar public_html completo: contiene cuatro raíces de otros dominios. Selección y exclusiones propuestas en history/BACKUP-PLAN.md, pendientes de aprobación.
- D-013: cPanel es la primera opción propuesta; cualquier archivo temporal debe nacer fuera de todas las raíces web. SSH/SFTP, FTPS y wget permanecen alternativas, sin conexión o ejecución iniciada.
- D-014: existe luzinter_oracion asociada a cadenadeoracion/; proponer exportación separada. Exclusividad de uso pendiente; exportación no autorizada aún.

## Resultados de adquisición — 2026-11-20

- D-015: respaldo por cPanel autorizado explícitamente; se conservaron TAR parcial, SQL e inventarios fuera del repositorio. La descarga web final fue manual por un bloqueo de la herramienta, sin eludirlo.
- D-016: no marcar el respaldo como íntegro: cPanel omitió una carpeta con nombre problemático. Recuperación por otro método aún no autorizada.
- D-017: detener la extracción antes de escribir original/: se detectaron seis rutas no UTF-8 y seis pares de nombres que difieren en mayúsculas. No deduplicar aunque sus hashes coincidan, ni renombrar automáticamente. Estrategia local pendiente de aprobación.
- D-018: el archivo temporal remoto permanece privado fuera de las raíces web; no se elimina sin autorización específica.

## Accesos existentes — 2026-11-20

- D-019: evaluación SSH/SFTP autorizada, sin nuevas claves o servicios. No hay conexión existente aportada por el usuario ni claves instaladas; el puerto 22 no se pudo confirmar. No crear acceso por implicación.
- D-020: alternativa FTPS evaluada sin credenciales. Proponer s500.v2nets.com:21, con validación completa del certificado y TLS; no usar ftp.luzinterior.org con una excepción de seguridad. Descarga selectiva por FTPS pendiente de aprobación.

## Recuperación selectiva completada — 2026-11-20

- D-021: el usuario autorizó la recuperación por FTPS y ejecutó la utilidad local con contraseña oculta; no hubo cambios de credenciales, cuentas o configuración remota. Actualiza los estados pendientes de D-016 y D-020.
- D-022: suplemento verificado e inventariado separadamente, sin sustituir el TAR previo. La omisión conocida está recuperada; no se afirma integridad exhaustiva respecto del servidor sin manifiesto independiente.
- D-023: mantener la extracción detenida; el suplemento añade dos rutas no UTF-8 (ocho en total). D-017 sigue vigente y cualquier copia con nombres compatibles necesita aprobación de su representación. No autoriza auditoría, implementación ni limpieza remota.

## Representación local compatible aprobada — 2026-11-20

- D-024: el usuario aprobó preservar TAR intactos y preparar copia compatible con macOS con mapa reversible. Actualiza D-017 y D-023 para permitir exclusivamente esta adaptación de nombres.
- D-025: referencia en original/ con contenido intacto y privado de solo lectura; ocho rutas representadas mediante mapeo de bytes Latin-1 a Unicode y seis variantes con sufijo determinista, sin deduplicar. Mapa completo y metadatos fuera de Git. No reescribir enlaces ni ejecutar código histórico.
- D-026: extracción e integridad local verificadas; fase local del Prompt 3 completada con los límites de history/EXTRACTION.md. No certifica inventario remoto exhaustivo ni autoriza auditoría, POC o eliminación del temporal remoto.

## Alcance de POC aprobado — 2026-12-02

- D-027: Implementar localmente cuatro vistas estáticas: entrada, bienvenida, portal y Oraciones. Aprobado tras revisar evidencia y propuestas.
- D-028: Conservar recursos originales seleccionados y sus bytes; poner copias dentro de public/assets/; jamás modificar original/.
- D-029: Navegación responsive; quitar Flash y autoplay; no incluir Joomla, formularios o pagos en esta primera muestra.
- D-030: Dependencias aprobadas: Astro, TypeScript, ESLint y Prettier; plugins prettier-plugin-astro, @astrojs/check y eslint-plugin-astro. Se documenta que eslint-plugin-astro es experimental. React no se justifica para páginas estáticas.

## Implementación y verificación de POC — 2026-12-02

- D-031: la primera muestra contiene cuatro rutas: entrada, bienvenida, portal y Oraciones. Assets seleccionados se copiaron byte a byte desde original/; checksums coinciden.
- D-032: sin red externa en la interfaz; se retiraron Google Fonts y se usan Georgia/Verdana del sistema. No autoplay, Flash, formularios ni pagos.
- D-033: TypeScript 6.0.3 fijado como compatible con astro check de la versión Astro instalada; TypeScript 7.0 no es compatible con este comando actualmente.
- D-034: validación técnica aprobada; la inspección visual manual de la POC queda pendiente. No se hizo commit, despliegue o cambio remoto.

## Corrección de dirección visual — 2026-12-04

- D-035: el usuario rechazó el estilo genérico de la primera POC y autorizó refactorizarla hacia una restauración visual cercana al sitio original, plenamente funcional con HTML5/CSS modernos.
- D-036: bienvenida conserva recursos gráficos y texto original, con ajuste de ancho de lectura, jerarquía, márgenes y respuesta móvil; audio manual.

## D-037 — Restauración fiel de las cuatro rutas de la POC (2026-12-04)

El usuario precisó que restaurar significa conservar una apariencia muy similar a las cuatro páginas originales, con HTML5, CSS y diseño adaptable. Se sustituyó la composición de tarjetas del portal por una estructura violeta continua con imágenes originales, invocación completa y enlaces en su orden original. La sección Oraciones vuelve a una composición azul centrada con índice en una columna. La entrada mantiene el marco verde y dorado, pero reemplaza Flash por una imagen estática y un enlace.

Los enlaces a páginas todavía no migradas apuntan al sitio original y se identifican como límite de esta muestra. No se incorporaron dependencias ni se modificaron archivos de original/, servicios remotos o producción.

## D-038 — Variante moderna paralela (2026-12-05)

El usuario solicitó una POC de diseño moderno que respete los colores de Luz Interior. Se implementó localmente bajo `/moderna/` con las mismas cuatro áreas de contenido. La restauración conservadora publicada en el subdominio de vista previa se conserva para comparación. La nueva variante usa la paleta original como referencia, composición editorial, lectura más cómoda y navegación responsive; no agrega dependencias ni modifica recursos originales. Esta solicitud autoriza la implementación local, no la publicación de la variante moderna.

## D-039 — Identidad egipcia en la variante moderna (2026-12-05)

El usuario observó que el símbolo genérico diluía la identidad visual y pidió dioses egipcios y animales, en particular gatos. Se reemplazó el símbolo del encabezado por una copia del sol alado del respaldo original. El portal incorpora la escena original de Isis y Maat. La portada presenta una ilustración nueva de Bastet con un gato, Horus y Anubis, identificada como nueva para no atribuirla al archivo histórico. Se conserva la paleta de cada sección, y los originales permanecen intactos.

El usuario aclaró que al cliente le gustó la POC original de restauración conservadora, no esta variante moderna. En ese momento, la variante moderna permanecía como alternativa local en evaluación.

## D-040 — Descartar la variante moderna (2026-12-05)

El usuario descartó completamente la variante moderna y decidió continuar por la línea tradicional de restauración. Se retiraron de la POC local las rutas `/moderna/`, su plantilla, su hoja de estilos y las tres imágenes usadas exclusivamente allí. Las decisiones D-038 y D-039 se conservan solo como historial; ya no describen el estado vigente. La restauración conservadora publicada en `poc.luzinterior.org` y el respaldo `original/` no se modificaron.

## D-041 — GitHub y publicación POC (2026-12-15)

GitHub main y publicación en raíz independiente autorizados. Workflow FTPS preparado, bloqueado por facturación; manual operativo según propietario. Producción, originales y respaldos protegidos. No Docker ni servicios adicionales sin aprobación.

## D-042 — Documentación

Diez documentos operativos en docs/; antecedentes en history/. Distinguir implementación de validación.
