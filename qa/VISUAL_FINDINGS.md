# Registro permanente de hallazgos y regresiones audiovisuales

Este registro es acumulativo. Nunca borrar un hallazgo al corregirlo. Identificar versión, evidencia, causa, reparación, prueba y estado. Una corrección de código no equivale a validación visual.

| ID | Hallazgo y evidencia histórica | Regla preventiva | Estado al preparar R5 |
|---|---|---|---|
| VQ-001 | V1: ecuaciones aisladas, sin camino algebraico; observación del usuario | Deducciones persistentes, conservar hipótesis y sustituciones, página nueva solo por cambio de objetivo | Implementado en V2; revisar cada clase |
| VQ-002 | V2: composición rígida; ecuaciones sobredimensionadas o pequeñas y espacio libre sin función | Elegir plantilla por objetivo; ajustar celdas por contenido, no inflar fórmulas para llenar espacio | Parcial; R5 amplía variedad |
| VQ-003 | V2: curva de acero suavizada donde debe ser bilineal, gráfico phi sin escalas claras | Curvas y escalas desde modelo; segmentos exactos, ejes, unidades y umbrales | Corregido en código; revisar fotogramas |
| VQ-004 | R1, run 46934223608: previsualización rechazada por baja luminosidad | Transiciones explícitas; conservar frames y logs incluso ante fallo | R2 superó gate; mantener |
| VQ-005 | R1–R3: 11, luego 4, luego 1 aviso de layout; etiqueta Whitney cruzada por eje | Márgenes y líderes separados; auditar etiquetas y trazos | R4 reportó cero avisos; no equivale a cero colisiones |
| VQ-006 | R3: punta de flecha pequeña desaparecía | Longitud proporcional y punta acotada; no falsear magnitudes | R4 implementado; comprobar visualmente |
| VQ-007 | R3: iteraciones 0.28 s y escritura 0.44 s, usuario no alcanzaba a entender | Pausas por complejidad, transición ≈1.1 s, lectura final ≥2.75 s, no acelerar voz | R4 implementado y aprobado por gate temporal |
| VQ-008 | R4, motion_02_03_25.jpg (≈01:26): figura c=114.375 mm, ecuación anterior 127.5 mm | Estado único; generar textos y ecuaciones desde el mismo estado; retirar valores antiguos antes de cambiar | R5 reparación programada; pendiente evidencia render |
| VQ-009 | R4, pilot_01_02.jpg: faltan ejes y, h, d′, proyecciones y explicación geométrica de pendiente | Datum común, cotas reales, proyección barras, distinguir ε de σ; κ=Δε/Δy | R5 reparación programada |
| VQ-010 | R4, pilot_03_03.jpg: cuatro diagramas correctos pero causalidad débil; pares resistentes no explícitos | Asociar colores/etiquetas; mostrar dos pares equivalentes, no dos secciones reales; verificar T1+T2=T | R5 reparación programada |
| VQ-011 | R4, pilot_04_01.jpg: expresión lineal de phi sin dominio visible | Mostrar tramos completos y distinguir mínimo 0.004 del límite 0.005; si Mn fijo, declarar ejercicio ilustrativo | R5 reparación programada |
| VQ-012 | R4: 36 frames no cubren todo movimiento; voz no escuchada | Muestrear estados y transiciones según eventos, vista móvil, registrar alcance de inspección; no afirmar aprobación auditiva sin escuchar | Abierto |
| VQ-013 | V2–R4: narración y gráficos sincronizados solo por fragmentos | Separar narración por decisión/idea, generar reloj de cada frase o fragmento; no afirmar alineación palabra a palabra sin marcas verificadas | R5 fragmentos más finos; alineación palabra a palabra pendiente |
| VQ-014 | R4: puntuación global cualitativa 7.4/10, legibilidad móvil 6/10 | Auditar tamaño real a 390 px, priorizar figuras útiles, evitar métricas inventadas | Abierto |
| VQ-015 | Primera paralelización más lenta que secuencial (854 vs 767 s; V2 1353 s) | Medir tiempos reales y cachés; no prometer aceleración por número de ejecutores | Abierto |

## Evidencia
- R1: https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46934223608
- R2: https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46934479347
- R3: https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46935157591
- R4: https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46935582602
- V2: https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46927974058
Los archivos de GitHub Actions tienen retención limitada. Registrar en texto el defecto, estado y criterios aunque caduquen los artefactos.

## Plantilla de cierre
ID, versión/commit, run, timestamp, evidencia, causa, corrección, prueba de regresión, resultado automático, revisión visual y auditiva, estado (abierto / corregido en código / verificado en render / cerrado). No cerrar por ausencia de warnings.
