"""Logica compartida: config, episodios, narracion TTS y postproceso con ffmpeg."""
import asyncio
import json
import re
import shutil
import subprocess
import unicodedata
from datetime import date
from pathlib import Path

import edge_tts

BASE_DIR = Path(__file__).resolve().parent
CONFIG_PATH = BASE_DIR / "config.json"
EPISODES_DIR = BASE_DIR / "episodes"

VOCES_SUGERIDAS = [
    "es-MX-JorgeNeural", "es-MX-DaliaNeural",
    "es-ES-AlvaroNeural", "es-ES-ElviraNeural",
    "es-AR-TomasNeural", "es-AR-ElenaNeural",
    "es-CO-GonzaloNeural", "es-CO-SalomeNeural",
    "es-US-AlonsoNeural", "es-US-PalomaNeural",
]


def slugify(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    texto = re.sub(r"[^\w\s-]", "", texto.lower()).strip()
    return re.sub(r"[-\s]+", "-", texto)[:60] or "episodio"


def cargar_config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def guardar_config(config: dict) -> None:
    CONFIG_PATH.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")


def listar_episodios() -> list[dict]:
    EPISODES_DIR.mkdir(exist_ok=True)
    episodios = []
    for carpeta in sorted(EPISODES_DIR.iterdir(), reverse=True):
        if not carpeta.is_dir():
            continue
        episodios.append({
            "nombre": carpeta.name,
            "tiene_guion": (carpeta / "guion.txt").exists(),
            "tiene_narracion": (carpeta / "narracion.mp3").exists(),
            "tiene_final": (carpeta / "episodio_final.mp3").exists(),
        })
    return episodios


def crear_episodio(tema: str, guion: str) -> str:
    nombre = f"{date.today().isoformat()}-{slugify(tema)}"
    carpeta = EPISODES_DIR / nombre
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / "guion.txt").write_text(guion, encoding="utf-8")
    return nombre


def ruta_episodio(nombre: str) -> Path:
    carpeta = (EPISODES_DIR / nombre).resolve()
    if carpeta.parent != EPISODES_DIR.resolve() or not carpeta.is_dir():
        raise FileNotFoundError(nombre)
    return carpeta


def leer_guion(nombre: str) -> str:
    guion_path = ruta_episodio(nombre) / "guion.txt"
    return guion_path.read_text(encoding="utf-8") if guion_path.exists() else ""


def guardar_guion(nombre: str, guion: str) -> None:
    (ruta_episodio(nombre) / "guion.txt").write_text(guion, encoding="utf-8")


async def _narrar(texto: str, voz: str, salida: Path) -> None:
    comunicador = edge_tts.Communicate(texto, voz)
    await comunicador.save(str(salida))


def generar_audio(nombre: str) -> None:
    carpeta = ruta_episodio(nombre)
    guion_path = carpeta / "guion.txt"
    if not guion_path.exists() or not guion_path.read_text(encoding="utf-8").strip():
        raise ValueError("El episodio no tiene guion todavia.")
    config = cargar_config()
    voz = config.get("voz_tts", "es-MX-JorgeNeural")
    texto = guion_path.read_text(encoding="utf-8")
    asyncio.run(_narrar(texto, voz, carpeta / "narracion.mp3"))


def postprocesar(nombre: str) -> None:
    carpeta = ruta_episodio(nombre)
    narracion_path = carpeta / "narracion.mp3"
    if not narracion_path.exists():
        raise ValueError("Primero genera la narracion.")
    final_path = carpeta / "episodio_final.mp3"
    comando = [
        "ffmpeg", "-y",
        "-i", str(narracion_path),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", "44100",
        "-b:a", "192k",
        str(final_path),
    ]
    try:
        resultado = subprocess.run(comando, capture_output=True, text=True)
    except FileNotFoundError:
        raise RuntimeError("No se encontro ffmpeg. Instalalo y agregalo al PATH.")
    if resultado.returncode != 0:
        raise RuntimeError(resultado.stderr)


def eliminar_episodio(nombre: str) -> None:
    shutil.rmtree(ruta_episodio(nombre))
