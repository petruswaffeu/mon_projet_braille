from flask import Blueprint, render_template, request
from app.modules.braille_translator import translate_to_braille, translate_to_text

main = Blueprint("main", __name__)

@main.route("/")
def index():
    return render_template("index.html")

@main.route("/translate", methods=["POST"])
def translate():
    texte = request.form.get("texte", "")
    resultat_braille = translate_to_braille(texte)
    return render_template("index.html", resultat_braille=resultat_braille)

@main.route("/reverse", methods=["POST"])
def reverse():
    braille = request.form.get("braille", "")
    resultat_texte = translate_to_text(braille)
    return render_template("index.html", resultat_texte=resultat_texte)