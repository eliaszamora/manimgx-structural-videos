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
