# Podcast IA

Interfaz web local para producir episodios de podcast en español: escribes o pegas el guion (por ejemplo, generado en un chat con Claude), la app lo convierte a voz con **edge-tts** (gratis, sin API key) y normaliza el audio final con **ffmpeg**.

## Requisitos

- Python 3.11+
- [ffmpeg](https://ffmpeg.org/download.html) instalado y disponible en el PATH (solo se usa para normalizar el volumen del audio final)

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

Doble clic en `start.bat` (Windows): abre el servidor y el navegador automáticamente en `http://127.0.0.1:5000`.

También puedes arrancarlo a mano:

```bash
py app.py
```

y abrir `http://127.0.0.1:5000` en el navegador. Desde ahí puedes:

- Crear un episodio nuevo (tema + guion).
- Generar la narración con la voz configurada.
- Normalizar y exportar el `episodio_final.mp3`.
- Editar la lista de temas sugeridos y la voz en **Configuración**.

Cada episodio se guarda en `episodes/<fecha>-<tema>/` con `guion.txt`, `narracion.mp3` y `episodio_final.mp3`.

El `episodio_final.mp3` se sube manualmente a Spotify for Podcasters (no tiene API pública de subida).
