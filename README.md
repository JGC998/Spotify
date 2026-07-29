<p align="center">
  <img src="static/portada.png" alt="Portada de El Hilo del Tiempo" width="260">
</p>

# El Hilo del Tiempo

Podcast de historia global narrado episodio a episodio: desde la Revolución Industrial hasta la actualidad, recorriendo distintas regiones del mundo en cada época.

> Un recorrido narrado, episodio a episodio, por los últimos dos siglos y medio de historia mundial: desde el traqueteo de las primeras máquinas de vapor hasta los algoritmos que hoy deciden lo que vemos. Cada episodio viaja a una región y un momento distintos —revoluciones, imperios, guerras, ideas que cambiaron el rumbo— para entender cómo llegamos hasta aquí.

Este repositorio es la interfaz web local que produce los episodios: escribes o pegas el guion (por ejemplo, generado con la skill `guion-podcast` de Claude Code, o pegado desde un chat), la app lo convierte a voz con **edge-tts** (gratis, sin API key) y normaliza el audio final con **ffmpeg**.

## Instalación en un ordenador nuevo

1. **Clona el repositorio**
   ```bash
   git clone https://github.com/JGC998/Spotify.git
   cd Spotify
   ```

2. **Instala Python 3.11+** si no lo tienes ([python.org](https://www.python.org/downloads/) o `winget install Python.Python.3.13`).

3. **Instala ffmpeg** (necesario solo para el paso de normalización final):
   ```
   winget install --id Gyan.FFmpeg -e
   ```
   Cierra y vuelve a abrir la terminal después de instalarlo para que el PATH se actualice.

4. **Instala las dependencias de Python**:
   ```
   py -m pip install -r requirements.txt
   ```

## Uso

Doble clic en `start.bat`: abre el servidor y el navegador automáticamente en `http://127.0.0.1:5000`.

También puedes arrancarlo a mano:
```
py app.py
```
y abrir `http://127.0.0.1:5000`.

Desde la interfaz puedes:

- Crear un episodio nuevo (tema + guion).
- Generar la narración con la voz configurada.
- Normalizar y exportar el `episodio_final.mp3`.
- Editar el nombre del podcast, su descripción, la portada, los temas sugeridos y la voz en **Configuración**.

Cada episodio se guarda en `episodes/<fecha>-<tema>/` con `guion.txt`, `narracion.mp3` y `episodio_final.mp3`. El `episodio_final.mp3` se sube manualmente a Spotify for Podcasters (no tiene API pública de subida).

## Escribir guiones con Claude Code

Este repo incluye la skill `guion-podcast` (`.claude/skills/guion-podcast/`). Al abrir Claude Code en esta carpeta, invócala con `/guion-podcast` (opcionalmente seguido del tema). Te hará preguntas de aclaración (motivo del episodio, enfoque, tono, puntos clave, duración) antes de escribir el guion, y al final puede guardarlo directamente como episodio nuevo en `episodes/`.

## El roadmap de episodios

`config.json` incluye una lista larga de temas ordenados cronológicamente, desde la Revolución Industrial (finales del s. XVIII) hasta el siglo XXI, cubriendo distintas regiones del mundo en cada época (Europa, América, Asia, África, Oriente Medio). Sirven como guía de qué grabar a continuación; se editan desde **Configuración** en la web o directamente en `config.json`.

## Portada

`static/portada.png` (3000×3000, formato recomendado por Spotify/Apple Podcasts). Puedes reemplazarla por otra imagen con el mismo nombre y ruta.
