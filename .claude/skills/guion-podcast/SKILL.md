---
name: guion-podcast
description: Redacta el guion de un episodio para el podcast de este proyecto (podcast-ia). Usar cuando el usuario pida escribir, generar o redactar el guion de un episodio nuevo, pida "el siguiente episodio" o "un guion sobre X". Antes de escribir hace preguntas de aclaracion (motivo del episodio, enfoque, publico, tono, puntos clave, duracion) y solo redacta el guion final una vez resueltas las dudas relevantes.
---

Esta skill guía la redacción del guion de un episodio para este podcast, siguiendo la configuración del proyecto (`config.json`), y lo deja listo para producir el audio.

## 1. Reunir contexto antes de escribir

Lee `config.json` para conocer `duracion_objetivo_minutos` (referencia de longitud, ~150 palabras/minuto) y los `temas` sugeridos. Si el usuario no dio un tema claro, pregúntale cuál es (puedes ofrecer los de `temas` como sugerencias); si ya venía en su pedido, no lo vuelvas a preguntar.

**Antes de escribir una sola palabra del guion**, resuelve estas dudas con el usuario (agrúpalas en una sola tanda de preguntas; si el usuario ya respondió algunas en su mensaje inicial, no las repitas — solo llena los huecos):

- **Por qué este episodio / qué busca lograr**: ¿informar de forma neutral, dar un ángulo u opinión propia, generar debate, contar una anécdota o historia, hacer un repaso divulgativo para principiantes? Esto define el tono de todo el guion.
- **Enfoque concreto dentro del tema**: un tema amplio (p. ej. "la guerra fría") admite muchos ángulos (cronología, personajes, curiosidades, consecuencias actuales...). Pide que lo acote si no está claro.
- **Público y tono**: casual y cercano, más serio o documental, con humor, para quien no sabe nada del tema o para quien ya lo conoce.
- **Puntos que no pueden faltar**: datos, anécdotas, fuentes o conclusiones concretas que el usuario ya tenga en mente y quiera que se incluyan sí o sí.
- **Duración**: confirma si usar la de `config.json` o una distinta para este episodio en particular.
- **Continuidad**: si es parte de una serie o continúa algo de un episodio anterior (mira `episodes/` si hace falta contexto).

No asumas respuestas para estos puntos si no son obvias por el pedido original — saltarse este paso produce guiones genéricos que luego hay que rehacer.

## 2. Escribir el guion

Con las dudas resueltas, escribe el guion completo respetando este estilo:

- Un solo narrador, en español, pensado para ser leído en voz alta.
- Frases cortas, tono conversacional y natural.
- Sin markdown, sin viñetas, sin encabezados.
- Sin acotaciones de audio como [música] o (pausa).
- Estructura: intro breve que enganche, desarrollo del tema, cierre que invite a seguir el podcast.
- Extensión objetivo: `duracion_objetivo_minutos * 150` palabras (o la duración acordada en el paso 1).

Muestra el guion completo en la respuesta, no solo un resumen.

## 3. Dejarlo listo para producir el episodio

Pregunta si el usuario quiere:

- **(a) Solo el texto**, para pegarlo a mano en "Nuevo episodio" de la interfaz web (`start.bat` / `http://127.0.0.1:5000`), o
- **(b) Guardarlo ya como episodio nuevo** en `episodes/`, listo para que en la web solo falte darle a "Generar narración".

Si elige (b), no reimplementes el slugify a mano: reutiliza la lógica real de la app ejecutando, desde la raíz del proyecto:

```
py -c "import lib; print(lib.crear_episodio('<tema>', '''<guion>'''))"
```

(o el equivalente con el guion leído desde un archivo temporal si es muy largo para pasarlo inline). Esto crea `episodes/<fecha-ISO>-<slug-del-tema>/guion.txt` con el mismo formato que espera `app.py`.
