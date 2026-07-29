"""Interfaz web local para gestionar episodios del podcast sin tocar archivos a mano."""
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, send_from_directory, url_for

import lib

app = Flask(__name__)
app.secret_key = "podcast-ia-local"


@app.context_processor
def inyectar_config():
    return {"app_config": lib.cargar_config()}


@app.route("/")
def inicio():
    return render_template("index.html", episodios=lib.listar_episodios())


@app.route("/config", methods=["GET", "POST"])
def config():
    cfg = lib.cargar_config()
    if request.method == "POST":
        temas_texto = request.form.get("temas", "")
        cfg["nombre_podcast"] = request.form.get("nombre_podcast", "").strip()
        cfg["descripcion"] = request.form.get("descripcion", "").strip()
        cfg["temas"] = [t.strip() for t in temas_texto.splitlines() if t.strip()]
        cfg["voz_tts"] = request.form.get("voz_tts", "es-MX-JorgeNeural").strip()
        try:
            cfg["duracion_objetivo_minutos"] = int(request.form.get("duracion_objetivo_minutos", 6))
        except ValueError:
            cfg["duracion_objetivo_minutos"] = 6
        lib.guardar_config(cfg)
        flash("Configuracion guardada.", "ok")
        return redirect(url_for("config"))
    return render_template("config.html", config=cfg, voces=lib.VOCES_SUGERIDAS)


@app.route("/episodios/nuevo", methods=["GET", "POST"])
def nuevo_episodio():
    cfg = lib.cargar_config()
    if request.method == "POST":
        tema = request.form.get("tema", "").strip()
        guion = request.form.get("guion", "").strip()
        if not tema or not guion:
            flash("El tema y el guion son obligatorios.", "error")
            return render_template("new_episode.html", temas=cfg.get("temas", []), tema=tema, guion=guion)
        nombre = lib.crear_episodio(tema, guion)
        flash("Episodio creado.", "ok")
        return redirect(url_for("ver_episodio", nombre=nombre))
    return render_template("new_episode.html", temas=cfg.get("temas", []), tema="", guion="")


@app.route("/episodios/<nombre>")
def ver_episodio(nombre):
    try:
        carpeta = lib.ruta_episodio(nombre)
    except FileNotFoundError:
        abort(404)
    return render_template(
        "episode.html",
        nombre=nombre,
        guion=lib.leer_guion(nombre),
        tiene_narracion=(carpeta / "narracion.mp3").exists(),
        tiene_final=(carpeta / "episodio_final.mp3").exists(),
    )


@app.route("/episodios/<nombre>/guion", methods=["POST"])
def guardar_guion(nombre):
    try:
        lib.guardar_guion(nombre, request.form.get("guion", ""))
        flash("Guion guardado.", "ok")
    except FileNotFoundError:
        abort(404)
    return redirect(url_for("ver_episodio", nombre=nombre))


@app.route("/episodios/<nombre>/audio", methods=["POST"])
def generar_audio(nombre):
    try:
        lib.generar_audio(nombre)
        flash("Narracion generada.", "ok")
    except (FileNotFoundError, ValueError) as e:
        flash(str(e), "error")
    except Exception as e:
        flash(f"Fallo al generar audio: {e}", "error")
    return redirect(url_for("ver_episodio", nombre=nombre))


@app.route("/episodios/<nombre>/postprocesar", methods=["POST"])
def postprocesar(nombre):
    try:
        lib.postprocesar(nombre)
        flash("Episodio final listo.", "ok")
    except (FileNotFoundError, ValueError, RuntimeError) as e:
        flash(str(e), "error")
    return redirect(url_for("ver_episodio", nombre=nombre))


@app.route("/episodios/<nombre>/eliminar", methods=["POST"])
def eliminar_episodio(nombre):
    try:
        lib.eliminar_episodio(nombre)
        flash("Episodio eliminado.", "ok")
    except FileNotFoundError:
        abort(404)
    return redirect(url_for("inicio"))


@app.route("/episodios/<nombre>/archivo/<archivo>")
def descargar_archivo(nombre, archivo):
    if archivo not in ("narracion.mp3", "episodio_final.mp3"):
        abort(404)
    carpeta = lib.ruta_episodio(nombre)
    return send_from_directory(carpeta, archivo)


if __name__ == "__main__":
    app.run(debug=True)
