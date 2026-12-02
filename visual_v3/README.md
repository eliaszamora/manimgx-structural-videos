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
