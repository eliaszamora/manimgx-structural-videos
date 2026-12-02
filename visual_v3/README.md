# Structural visual v3 — banco de pruebas
La versión completa anterior se conserva sin cambios. Este paquete experimental usa ManimGX 0.1.1 y Kokoro 0.9.4, voz em_alex, sin credenciales ni servicios de pago.

## Arquitectura
- engineering.py: modelo de sección, dominio piloto 75–200 mm, signos, áreas y corrección parcial, bisección y phi. Contraste con el modelo anterior para 126 estados y valores del ejemplo.
- layout.py: seis plantillas con cajas no intersectantes, márgenes, ajuste de objetos y jerarquía de ecuaciones. Tres se ejercitan en este piloto. El ajuste conserva tamaño máximo, controla reducción excesiva y evita desbordes de cajas; no sustituye la revisión de solapamientos internos ni mide todavía todas las alturas reales de caracteres en píxeles.
- graphics.py: sección, deformaciones, Whitney, resultantes, cotas, residual y phi con ejes afines. Fuerzas de compresión expresadas como magnitudes, flechas en cara derecha, separadas horizontalmente sin alterar las elevaciones. Para la figura de resultantes se exige acero superior completamente interceptado.
- scene.py: preflight geométrico, doce estados estáticos y animación de cuatro bloques. Las transiciones recalculan estados físicos discretos, no un updater continuo por frame. Mantiene escalas fijas por panel mediante viewport de referencia, con revisión visual pendiente.
- pilot_story.json: narración y ecuaciones de cada fragmento. Tres pilotos principales (compatibilidad, bisección y momento nominal) más corrección del gráfico phi.
- voice.py: Kokoro y reloj de audio cuantizado. audit.py: dimensiones, duración, pistas y mosaicos a escala móvil.

## Flujo
El workflow visual_v3_pilot.yml se ejecuta únicamente por solicitud explícita o cambio de production/visual_v3_request.json. Primero crea una previsualización silenciosa en 720p15; si supera las comprobaciones automáticas, crea el piloto narrado 720p30. La revisión humana de ambas salidas ocurre antes de cualquier clase completa en 1080p60. No se considera aprobado solo por éxito de CI.

## Criterios de revisión
1. Alineación de sección, deformación, bloque y fuerzas en el mismo datum; escalas físicas estables.
2. Lectura en un teléfono de 390 px de ancho, ecuaciones de importancia comparable con escala consistente, sin solapamientos; no llenar el espacio con decoración.
3. Deducciones con contexto y pasos visibles, especial atención al cambio de bloque.
4. Comprobación de signos, residual, brazos, valor nominal y phi. La compresión controlada y el mínimo 0.004 corresponden al caso ACI 318-08 indicado, no a una auditoría normativa chilena.
5. Revisar fotogramas, movimiento y voz; anotar timestamps y corregir antes de extender a los 21 capítulos.
6. No sustituir ManimGX ni Kokoro. No usar este piloto como verificación profesional de diseño.

## Alcance pendiente
Biblioteca general de vigas, comparación, gráficos constitutivos arbitrarios, componentes de interacción, coloración matemática por término, alineación tipográfica avanzada por igual y auditoría automática de colisiones internas. Integrar las composiciones a la clase completa solo después de revisar el piloto.

## Revisión 4 — ritmo y auditoría de movimiento
La revisión 3 produjo un piloto de 147.37 s. El registro nativo todavía señaló una colisión entre la etiqueta de Whitney y su eje. Se reemplazan puntas de flecha genéricas por flechas proporcionales con punta acotada; se separa la etiqueta de Whitney y se hace explícito el intervalo de bisección. Las transiciones relevantes duran 1.10 s más 1.25 s de inspección; la variación gradual de c en compatibilidad dura 5.10 s en seis estados. Se muestran tres iteraciones siguientes de bisección y luego el resultado de las restantes, sin fingir que cada iteración está representada. Las ecuaciones se revelan en 0.90 s con 0.55 s de lectura entre ellas, y al final de cada fragmento se reservan al menos 2.75 s. El reloj de Kokoro se amplía para no acelerar ni cortar la narración. La sincronización sigue siendo por fragmento y no por palabra; deberá revisarse con el video. El informe de ritmo y 24 imágenes intermedias complementan los 12 fotogramas de cierre. Un render exitoso no implica aprobación visual.

## Revisión 5 — prevención de regresiones
- Registro permanente obligatorio: `qa/VISUAL_FINDINGS.md` (15 hallazgos históricos VQ-001 a VQ-015). Las reglas también figuran en AGENTS.md y la skill estructural. Los estados quedan pendientes de verificación visual, no cerrados por el mero commit.
- Cinco bloques y 21 fragmentos: compatibilidad (3), bisección (9), momento nominal (4), pares equivalentes (2), factor phi (3). La bisección se genera en states.py desde el mismo modelo: dos extremos, tres iteraciones cada una con cálculo y actualización, y convergencia. Se conservan los ejes del gráfico; desaparecen valores viejos antes de aparecer los nuevos. El audio de cada decisión empieza después de que su estado se hace visible. No se interpola texto numérico. 
- Verificación matemática: `python visual_v3/states.py` comprueba signos, punto medio, reducción a la mitad, convergencia y equivalencia de pares; la auditoría contrasta la traza de render con los estados esperados y exporta nueve imágenes de estado estable. Las etiquetas de la sección, flechas y fórmulas también requieren examen visual real.
- Cotas de compatibilidad y triángulo de pendiente; barras de fuerza en escala fija; foco por encabezado/ecuación; descomposición de pares y dominios completos de phi con ejemplo de Mn fijo. Los resaltados son por elemento y fila, no todavía por términos individuales de una misma ecuación.
- 21 previsualizaciones, 63 fotogramas representativos del video y 9 de estado estable adicionales, si el flujo termina. Sigue pendiente sincronización por palabra, alineación tipográfica por igual, auditoría completa de audio y migración de los 21 capítulos originales. 

## Revisión 6
Se mantienen cinco bloques, 21 fragmentos y las verificaciones matemáticas R5. Se rediseña compatibilidad; se separan geometría fija, animación geométrica y cifras en bisección; se agregan leyenda de fuerzas, normalización de cero, colores semánticos y cálculo numérico de los pares. El preflight de layout bloquea la narración cuando ManimGX informa avisos positivos. La auditoría añade 24 fotogramas de transición a los 72 de R5 (96 previstos en total), más 21 previsualizaciones. Pendiente inspección real de salida y audio; no se sustituye por puntuación automática.
