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


## Auditoría R5 — 2 de diciembre de 2026
Run [46957256311](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46957256311), commit 77a579312fd05faf26b017087b82e72e66113b79. Artefacto 15647786199. 293.50 s, 1280×720/30 fps, H264/AAC con duraciones iguales (ffprobe). Revisión de mosaicos de 21 estados finales, 42 muestras intermedias, nueve estados de bisección y seis fotogramas extra alrededor de la transición 117.17 s; inspección a resolución completa de compatibilidad, bisección, momento, pares y phi. No se escuchó la narración ni se revisaron todos los cuadros.
- VQ-008: verificado en estados estables 9/9 y transición muestreada 116.97–120.17 s; desaparecen valores anteriores antes de entrar los nuevos. Ejemplo: 114.375 mm, R=+39.03 kN. Conservar regresión; no certificar toda transición no muestreada.
- VQ-009/VQ-005: regresión abierta. Ocho avisos nativos (previsualización y render), todos en compatibilidad, 1.15–50.4 s. En pilot_01_02.jpg: y solapa Compresión, d′ interceptado por cota contigua, Δε sobre polígono; cuatro etiquetas pequeñas (c, y, ε, Δε) y punta del eje sobre Compresión. Reorganizar cotas y regiones; no resolver reduciendo globalmente tipografía. Verificar a 390 px y comparar los tres estados de compatibilidad antes de exportar.
- VQ-010: pares equivalentes y momento verificados en muestras; falta mostrar conexión física y resaltado de términos internos, valores M_n1 y M_n2 y suma con unidades. Mantener T1+T2=T.
- VQ-011: dominio de phi completo visible en pilot_05_02.jpg, ejemplo Mn fijo explícito; usar signo ≈ para phi redondeado a 0.817.
- VQ-007: pausas finales registradas 5.03–13.37 s. Cumple piso, pero revisar duración según complejidad; más segundos no equivalen a mayor aprendizaje.

| ID nuevo | Hallazgo R5 | Prevención / prueba | Estado |
|---|---|---|---|
| VQ-016 | Bisección: durante transición de 117.17 s desaparece toda la figura y ecuaciones mientras se conservan ejes; cambio legible pero discontinuo | Conservar geometría fija y curva, animar solo marcador/bloque, retirar números viejos antes del cambio; extraer frames antes/durante/después | Abierto |
| VQ-017 | state_02_09.jpg: residual se muestra como -0.00 kN | Normalizar cero a precisión de pantalla, conservar valor interno; prueba de formato para ± valores inferiores a media unidad de redondeo | Abierto |
| VQ-018 | pilot_02_03.jpg: barras de fuerza sin leyenda de las dos componentes de compresión; comparación útil pero significado del dorado implícito | Leyenda Cc/C′s/T, escala común fija y unidades; verificar a tamaño móvil | Abierto |
| VQ-019 | pilot_04_02.jpg: pares correctos pero sin resultado numérico de cada momento y sin puente visual hacia el momento total | Mostrar valores y brazos con unidades, suma numérica y resaltado selectivo; conservar igualdad de magnitudes | Abierto |
| VQ-020 | pilot_05_02.jpg: phi=0.817 escrito como igualdad exacta, aunque es redondeo; comparar Mn fijo sin inducir que cambia la misma sección | Usar ≈, declarar alcance ilustrativo, verificar dominio y unidades | Abierto |
| VQ-021 | R5 293.5 s vs R4 194 s aprox.: se añadieron nueve estados de bisección y pares, pero la repetición de estados y pausas largas puede reducir fluidez | No fijar duración máxima arbitraria; adaptar lectura al contenido, evitar desaparecer elementos estáticos y comprobar ritmo auditivamente | Abierto |

R5 sigue siendo candidato. No se han corregido aún los nuevos defectos ni se ha lanzado R6.

## R6 — correcciones implementadas, pendientes de render
- VQ-005/009: sustituir cotas apiladas por regla de profundidad con carril de etiquetas separado; ampliar triángulo de pendiente y rotular las regiones fuera del eje. Comprobar tres estados de compatibilidad y móvil. 
- VQ-008/016: separar curva/contorno/armaduras fijos, geometría variable y texto numérico. Retirar cifras antes del movimiento y reintroducirlas desde el nuevo estado; conservar la geometría si solo cambia el intervalo. Se exportan 24 muestras antes/durante/después de los ocho cambios de bisección. 
- VQ-017: normalización de -0.00 con prueba de valores positivos, negativos y cercanos a cero; no modificar precisión del modelo.
- VQ-018: leyenda cromática de tracción, hormigón y armadura superior; escala de barras fija. 
- VQ-019: desarrollo numérico de ambos pares, 291.74 y 76.99 kN·m; pruebas de valores y suma. Colores por término en M_n=C_c z_c+C'_s z_s. 
- VQ-020: usar aproximación en phi redondeado y momento; tramo activo resaltado; mantener declaración de Mn fijo.
- VQ-021: narración más concisa en actualizaciones repetidas, sin eliminar las decisiones. No acelerar voz ni bajar el piso de lectura.
- Nuevo gate: una previsualización con un conteo positivo de avisos nativos de layout detiene el render narrado y conserva diagnóstico. No se puede inferir aprobación visual de la ausencia de avisos.
Estado: correcciones en código; **no cerradas** hasta auditar evidencia real. La alineación por igualdad, sincronía palabra a palabra y escucha de la voz siguen pendientes.

## R6.1 — regresión de composición detectada antes de narrar
Run [46961732844](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46961732844), artefacto diagnóstico 15650188685. Pruebas matemáticas aprobadas; 21 previsualizaciones completas, contraste correcto; 17 avisos nativos bloquean la narración como se pretendía. Inspección de preview_02.jpg y preview_06.jpg confirma la etiqueta epsilon_s contra el borde de la recta/polígono y los rótulos T/C muy próximos a la sección y barras. VQ-005 continúa abierto. Corrección: carril exterior para epsilon_s, mayor separación vertical y menor altura del esquema de sección en bisección, separación de la leyenda. Mantener el gate, no rebajar controles. Verificar los 21 fotogramas y la transición antes de cerrar. La duración de 17m54s incluye preparación; el registro informa solo 15.5 s para el render estático. No se generó MP4 narrado R6. 

## Auditoría R6.1 — 2 de diciembre de 2026
Run [46975579016](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/46975579016), commit 4ea9c06523b8eff4cdf6ced6af2ef0a558fdefb7, artefacto 15655873749. MP4 303.633 s, H264 1280×720/30, AAC 303.633 s (ffprobe). 126 estados estructurales y 9 estados de bisección validados. ManimGX: cero problemas en 63 muestras de preview y 179 de video narrado. Inspección de mosaicos de 21 estados finales, 42 intermedios y 24 muestras de transición; además imágenes completas pilot_01_02, pilot_02_09 y pilot_04_02. No se escuchó audio ni se revisaron todos los cuadros.
- VQ-005/009: corregidos los avisos de R6 en muestras inspeccionadas; regla de profundidad, triángulo de pendiente y etiquetas legibles a 720p. No implica ausencia universal de colisiones.
- VQ-008/016: las ocho transiciones muestreadas conservan contorno, armaduras, curva y ejes; cifras retiradas durante el cambio, nuevas cifras al terminar. No certificar consistencia física exacta de cada fotograma interpolado: Transform interpola geometría.
- VQ-017/018: residual final 0.00 kN sin signo negativo y leyenda visible, verificados en pilot_02_09.
- VQ-019/020: valores de pares 291.74 y 76.99 kN·m y suma 368.73; ecuaciones coloreadas por términos, phi redondeado con aproximación. Verificados en muestras finales.
- VQ-021: duración aumenta 10.13 s respecto a R5 (3.45%). Pausas finales 5.30–13.37 s; no se ha comprobado aún ritmo auditivo. No concluir optimización temporal.

| ID | Hallazgo | Prevención | Estado |
|---|---|---|---|
| VQ-022 | Compatibilidad y bisección: figura menor que el área disponible, especialmente sección y barras de bisección; cotas próximas a 0/d' y d/h en pantalla pequeña | Composición con escala física mayor y carriles de etiquetas; comprobar a ancho móvil de 390 px, no reducir toda la figura para corregir colisiones | Abierto |
| VQ-023 | Pares: en el segundo bloque se pierde el desarrollo del primer par; el resultado aparece otra vez en la suma sin su expresión de origen | Conservar una línea resumen del primer par y disponer cálculo de cada contribución bajo su propia figura, con suma común | Abierto |
| VQ-024 | Bisección: Transform conserva los elementos fijos pero interpola posiciones y fuerzas entre estados; no prueba que cada estado intermedio corresponda al modelo no lineal | Usar muestras calculadas desde c y transición por geometría coherente, o identificar explícitamente como transición esquemática sin cifras | Abierto |
R6.1 es candidato visual avanzado. Pendientes escucha, ritmo, legibilidad móvil y ampliación a clase completa; no se lanza nueva revisión por esta auditoría.

## Clase de diseño a flexión — intento 1 (2026-12-03)
Run [47035749892](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47035749892), artefacto diagnóstico 15685819274. Pruebas de 126 estados y diseño simbólico (acero superior elástico, en fluencia, fuera del bloque y rama simple) aprobadas. 30 previsualizaciones renderizadas; contraste aprobado. Gate de composición rechazó 2 problemas: etiqueta de tensión de Whitney -0.85f'_c sobre encabezados Bloque bruto y Primer par. No se generó narración ni MP4 1080p.
- VQ-025 (regresión de VQ-005): al reutilizar un componente previamente auditado dentro de una composición diferente, sus etiquetas locales pueden invadir encabezados externos. Reservar carriles independientes y revalidar el conjunto completo, no solo el componente. Reparación: bajar sección y bloque a top=.90, subir encabezados a y=2.20, separar etiquetas inferiores. Pendiente confirmar con nueva previsualización y render. Gate sin cambios. Evidencia de esta anotación: registro nativo, no inspección de píxeles.

## Clase de diseño a flexión — revisión 2 (2026-12-03)
Run [47036424167](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47036424167), artefacto 15686927972. 540.65 s, 1920×1080 a 60 fps, H264/AAC de igual duración verificados por ffprobe. Pruebas 126 estados y casos de diseño aprobadas; cero avisos nativos en 90 muestras de previsualización y 284 narradas. Inspección del mosaico de 30 estados finales y de los fotogramas completos pilot_03_02 y pilot_10_03. VQ-025: sin avisos en el nuevo render; mantener prueba de composición. No se escuchó la voz ni se inspeccionaron todos los cuadros ni todas las muestras intermedias.
- VQ-026: pilot_10_03 (425.53 s), ecuaciones para acero superior fuera del bloque pero figura lo muestra dentro; contradicción pedagógica. En pilot_05_03/04 se reutiliza la misma geometría para los casos dentro/fuera/parcial. Crear variantes explícitas con a<d'<c (fuera), barra interceptada parcial y completa; comprobar correspondencia geométrica, no solo ecuaciones. Abierto.
- VQ-027: pilot_03_02 (91.56 s), se destacan condiciones de tracción superior mientras figura muestra compresión. Ilustrar los tres casos con geometrías correctas y resaltar únicamente el caso activo. Abierto.
- VQ-028: mosaico: escenas de ecuaciones cortas y pares dejan mucho espacio libre; la representación fija de barras y bloque no demuestra el proceso de diseño, y A'_s aparece debajo de la sección en el panel de Whitney sin líder. Añadir referencias directas a las capas y composiciones adaptativas; mantener derivaciones, evitar llenar por decoración. Abierto.
Candidato disponible, sin nueva ejecución lanzada en esta auditoría. No certificar aprobación audiovisual o normativa integral.


## Córdova 4.1.3–4.1.4 — revisión 2 (2026-12-04)
Run [47270727844](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47270727844), diagnóstico 15810438182. Comprobaciones matemáticas aprobadas. Render silencioso abortado por RuntimeError: unknown shape, en FadeIn de la escena (línea 141).
- VQ-029: causa probable: reutilización del mismo grupo chrome después de FadeOut entre beats; ManimGX puede liberar identificadores nativos. Crear un nuevo chrome por cada beat silencioso, como en flexure_design previamente renderizado; conservar chrome persistente en modo narrado hasta fin de capítulo. Revisar evidencia del siguiente render. Estado: corregido en código, pendiente verificar.


## Córdova — revisiones 3–5 (2026-12-04)
R3 run 47271392867 quedó estancado en preflight/instalación; logs 404. R4 run [47276023513](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47276023513) aprobó ocho pruebas y el modelo, pero agotó seis minutos en instalación apt sobre Ubuntu 26.04 (diagnóstico 15813806202). VQ-030 (infraestructura): fijar Ubuntu 24.04 LTS, detectar paquetes existentes, evitar actualizar índices si no es necesario y acotar cada operación apt. No se identifica el servidor o paquete exacto causante del bloqueo. R5 pendiente de verificar; VQ-029 tampoco se ha validado en render.


## Córdova — R5 failure and infrastructure diagnostic
Run [47277344302](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47277344302), artifact 15813589328. System installation successful on Ubuntu 24.04 (VQ-030 verified for this run); native preview again failed with exactly `unknown shape 17428318630095462687` at FadeIn. VQ-029 remains open; fresh chrome alone insufficient. New isolated tests distinguish temporary allocation, repeated glyphs, component composition, animation vs add and preflight. No root cause claimed until probe evidence. Native version locked to successful installation manifest. No full render triggered in this infrastructure commit.


## Diagnóstico GX-1 — 2026-12-04
Run [47278407085](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47278407085), artifact [15814746399](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47278407085/artifacts/15814746399). 23/27 cases native-render pass. All 12 unique panel states passed. The three long sequences (equations only, compositions with and without preflight) reproduce identical unknown shape 17428318630095462687 at chapter 15 beat 1; previous beat 14/2 completes. VQ-029 narrowed to equation rendering or interaction; chrome reuse and preflight alone are not sufficient explanations. first_add native completion observed but frame seek failed (separate extraction issue). New targeted tests isolate rows and preceding beat, serial vs parallel FadeIn, and equivalent formula typesetting alternatives in complete composition. Preserve original lesson until candidate evidence; no full narrated render.


## GX-2 and serial regression — 2026-12-04
Run [47278987913](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47278987913), artifact 15815305316. 13/17 native probes passed. Every original row and chapter 15/1 passed in isolation; 14/2→15/1 also passed; all original equations passed in a serial FadeIn/FadeOut sequence (12.64 s). Four equivalent typesetting variants each failed in full parallel compositions at the identical native shape ID. Thus no evidence for changing LaTeX; concurrency/accumulated renderer state is implicated, exact engine internals remain unconfirmed. VQ-029 mitigation: serialize top-level animations in the Cordova preview and narrative; budget each removal and sample completed compositions using actual serial preview schedule. Regress all equations and compositions with and without preflight, then actual silent preview with unchanged layout gate. No audio or final render triggered. Pending native and visual evidence. GX-1 static frame extraction issue no longer reproduced in GX-2 target_static.


## GX-3 — serial native render verified; layout gate failed (2026-12-04)
Run [47279555006](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47279555006), evidence [15815600179](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47279555006/artifacts/15815600179). 22/22 native probes passed, including complete serial equations and compositions with/without preflight. Actual production preview completed all 34 beats (88.40 s, 1280x720, 15 fps), 34 frames nonblank, no unknown-shape exception. VQ-029 mitigation verified for the full silent lesson; narrated render not yet verified. VQ-031: 20 native layout problems: a/c labels 18 px tall at 1080p (10 grouped reports), strength-chart tick labels intersecting axis/grid lines (10 grouped reports). Increase a/c MathTex from 29 to 44, reserve larger horizontal label lane, move tick labels outside axis and shorten plot width, separate x labels and axis title. Gate unchanged; pending rerender and pixel review. No full render triggered.


## GX-4 — 2026-12-04
Run [47280141018](https://github.com/eliaszamora/manimgx-structural-videos/actions/runs/47280141018): all quick native regressions passed, full silent lesson 88.40 s rendered again. VQ-031 reduced from 20 to 3 native warnings; remaining three are intersections of label 'Con acero superior' with lines in qualitative deflection plot (15.6–16.8 s). Move both curve labels into a dedicated legend band above the plot, separate axis caption. No thresholds changed. R6 production will proceed to narration only if native regression and preview gates pass. Pixel and audio review remain outstanding.
