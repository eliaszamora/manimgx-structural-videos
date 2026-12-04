# Instrucciones para agentes (Codex, Claude Code y asistentes compatibles)

Este repositorio es exclusivamente para videos didácticos de ingeniería estructural.

- **Leer** [la skill de QA estructural](.agents/skills/structural-video-quality/SKILL.md) antes de editar escenas, guiones o narración.
- No modificar la convención de signos sin documentarla y actualizar simultáneamente fórmulas, dibujos y tests.
- No copiar scripts de GitHub ajenos ni ejecutar `curl | bash` sin revisión.
- Antes de un render largo: pasar tests de equilibrio/compatibilidad y prueba sintáctica.
- Antes de entregar: verificar duración de video y audio, contact-sheet, fotogramas a escala móvil, errores de signos y reproducción real.
- Para las voces: preferir alternativas gratuitas en CPU; usar la misma frase al comparar voces y no representar un acento como chileno sin escucharlo.
- **No afirmar** que un problema visual está corregido sin un fotograma posterior que lo demuestre.

## Flujo operativo para cada video nuevo

1. **Plan**: abrir una ficha del director en `production/brief_template.json`: apoyos, cargas, convención de ambas caras, concepto erróneo a corregir, ocho u otros bloques con evidencia física y narración.
2. **Engineering gate**: ejecutar el modelo analítico y contrastarlo con anaStruct en `python -m qa.anastruct_crosscheck`; si la estructura es distinta, escribir casos FEM propios y comparar signos con la convención declarada.
3. **Story gate**: aplicar principios de Manim Video Lab, motion-skills y 3brown1blue: evidencia física antes de fórmulas, una sola focalización, zonas protegidas, tipografía legible, ritmo con pausas justificadas.
4. **Render**: ManimGX sigue siendo el motor; NUNCA sustituir por Manim CE silenciosamente. Consultar la API de ManimGX antes de adaptar ejemplos de otras librerías.
5. **Audio**: voz predeterminada **Kokoro `em_alex` natural, speed=.98 y sin desplazamiento artificial de tono**; el guion debe caber sin recortar frases ni acelerar más del 10%.
6. **Video QA**: `qa/video_audit.py` y revisión manual de cada capítulo: fotogramas a 390 px, deformada, signos, flechas de corte, curvatura y momento, partes estáticas y pronunciación.
7. **Entrega**: solo declarar `PASS` audiovisual si el último render corregido fue revisado. Los tests automáticos no sustituyen una inspección ingenieril.

Las skills son guías para el agente: no son plugins de renderizado. Integrar sus criterios y scripts solo si se auditan dependencias y licencias.

## Bloqueo de sustituciones y lecciones de hormigón armado

- ManimGX auténtico y Kokoro `em_alex` son requisitos de publicación. Si falla la instalación, el render o la voz, detener la publicación y comunicar el bloqueo; no reemplazar por Pillow, Matplotlib, eSpeak u otro motor o narrador sin autorización explícita.
- Conservar lecciones anteriores; usar directorios y workflows independientes.
- Para secciones de hormigón armado, sustituir la comparación FEM de vigas por verificación independiente de compatibilidad, equilibrio axial, momentos y casos de fluencia. Validar también el primer momento del segmento circular si se descuenta hormigón parcialmente interceptado.
- El reloj audiovisual debe proceder de cada fragmento de voz real. Inspeccionar cada capítulo y todos los fotogramas representativos; 1080p60 es objetivo de render nativo, no de reescalado. Un artefacto CI es candidato, no versión aprobada, hasta revisión audiovisual humana.

## Memoria de calidad acumulativa (obligatoria)
Antes de diseñar cualquier video leer `qa/VISUAL_FINDINGS.md`. Registrar cada defecto nuevo con ID estable, versión, timestamp, evidencia y estado; conservar historial y añadir prueba de regresión cuando sea viable. No declarar cerrado un hallazgo sin revisar evidencia posterior. 
- Un estado matemático alimenta simultáneamente figura, valores, residual y ecuación. Retirar números obsoletos antes de mover el modelo; evitar interpolar texto numérico entre estados discretos.
- Figuras: datum, signos, cotas, ejes y unidades; fuerzas y brazos fieles a escala, colores semánticos y pares equivalentes explícitos. No confundir la deformación con la tensión.
- Composición por propósito; no agrandar ecuaciones para ocupar vacío. Verificar a 390 px, muestrear transiciones y estados estables.
- Ritmo: pasos físicos distinguibles, lectura final >=2.75 s como piso, ampliar según complejidad. Voz natural sin recorte. Usar fragmentos por decisión; no afirmar sincronización palabra a palabra sin evidencia.
- Cero warnings automáticos no demuestra aprobación visual ni auditiva. Guardar hallazgos incluso si CI falla. No publicar candidato como versión final.


## Gate de infraestructura ManimGX
Para un componente nuevo o error nativo, primero ejecutar el diagnóstico independiente `.github/workflows/gx_diagnostics.yml`; consultar `docs/GX_INFRASTRUCTURE_AUDIT.md`, `qa/gx_probe_scene.py`, `qa/gx_probe_runner.py`. No iniciar narración ni producción completa si fallan primitivas, secuencias o composición. Registrar última escena, versiones y evidencia; no inferir causa raíz de una excepción genérica. Reutilizar `production/setup_gx_system.sh` y `production/requirements-gx.lock` en la lección Córdova. La prueba de render no sustituye el gate de layout ni revisión humana.
