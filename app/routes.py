from flask import Blueprint, render_template, request, jsonify
from app.modules.braille_translator import translate_to_braille, translate_to_text
from app.modules.tts_engine import speak_text

main = Blueprint("main", __name__)

# ─── Page principale ───────────────────────────────────────
@main.route("/")
def index():
    return render_template("index.html")

# ─── Texte → Braille ───────────────────────────────────────
@main.route("/translate", methods=["POST"])
def translate():
    texte = request.form.get("texte", "")
    resultat_braille = translate_to_braille(texte)
    return render_template("index.html", resultat_braille=resultat_braille)

# ─── Braille → Texte ───────────────────────────────────────
@main.route("/reverse", methods=["POST"])
def reverse():
    braille = request.form.get("braille", "")
    resultat_texte = translate_to_text(braille)
    return render_template("index.html", resultat_texte=resultat_texte)

# ─── Lecture vocale ────────────────────────────────────────
@main.route("/speak", methods=["POST"])
def speak():
    data  = request.get_json()
    texte = data.get("texte", "")

    if not texte:
        return jsonify({"status": "erreur", "message": "Aucun texte reçu"})

    speak_text(texte)
    return jsonify({"status": "ok", "message": "Lecture terminée"})

# ─── Import fichier texte ──────────────────────────────────
@main.route("/upload", methods=["POST"])
def upload():
    fichier = request.files.get("fichier")

    # Vérifie qu'un fichier a bien été envoyé
    if not fichier or fichier.filename == "":
        return render_template("index.html",
                               erreur_upload="Aucun fichier sélectionné.")

    # Vérifie que c'est bien un fichier .txt
    if not fichier.filename.endswith(".txt"):
        return render_template("index.html",
                               erreur_upload="Seuls les fichiers .txt sont acceptés.")

    # Lit le contenu du fichier
    contenu = fichier.read().decode("utf-8")

    # Traduit le contenu en Braille
    resultat_braille = translate_to_braille(contenu)

    return render_template("index.html",
                           texte_fichier=contenu,
                           resultat_braille=resultat_braille)