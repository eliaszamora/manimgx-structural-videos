# Secciones doblemente armadas

Lección de 21 capítulos, con escenas vectoriales ManimGX y narración Kokoro em_alex natural. Reloj determinado por cada frase, no por duraciones fijas. Verificar primero `python lesson_rc/model.py`; luego `python lesson_rc/voice.py` y `manimgx render lesson_rc/scene.py -r 1920x1080 --fps 60`. ACI 318-08, flexión nominal sin axial, no certifica cumplimiento integral chileno. El MP4 de CI es candidato hasta revisión de todos los capítulos y escucha humana. No sustituir motores ni voces por alternativas de inferior calidad.


## Producción paralela (piloto)
- Workflow `.github/workflows/lesson_rc_parallel.yml`: cuatro grupos independientes; una prueba de ingeniería central, narración Kokoro y ManimGX nativo por capítulo, y montaje único sin recodificar el video.
- Se conserva el flujo secuencial manual como referencia. No se ejecuta por modificaciones ordinarias de código. Una solicitud explícita en `production/rc_render_request.json` o una ejecución manual inicia el render paralelo.
- Calidad draft 854×480/15, review 1280×720/30, final 1920×1080/60.
- Cachés separadas por contenido: audio (texto, voz, reloj) y video (escena/modelo, capítulo, versión y calidad). Un cambio al modelo o a la escena compartida invalida los videos afectados; no se afirma granularidad por función. Los cachés pueden ser expulsados por GitHub. Se reutilizan descargas del modelo Kokoro, no se garantiza caché de todas las dependencias.
- Se mide tiempo real de pared hasta la exportación y duración de cada capítulo; referencia anterior 337.2 s de render ManimGX y alrededor de 767 s de ejecución total. El primer render incluye cachés frías. No prometer aceleración antes del benchmark.
- Un estado de commit `rc-parallel` contiene el enlace a la ejecución; el job aislado de estado solo tiene permiso para escribir estados, no requiere secretos. El estado success indica exportación automática, no aprobación audiovisual.
- Los artefactos contienen video candidato, reloj, informe y mosaicos; inspeccionar legibilidad, sincronía, narración y geometría antes de aprobar. No sustituir motores si el piloto falla.
