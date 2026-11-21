# BrailleApp : traduction Texte ⇄ Braille

![Python](https://img.shields.io/badge/Python-3-blue)
![Flask](https://img.shields.io/badge/Flask-web-lightgrey)
![Accessibilité](https://img.shields.io/badge/th%C3%A8me-accessibilit%C3%A9-purple)

Application web qui rend un texte accessible aux personnes déficientes visuelles :
elle traduit du texte en braille, du braille en texte, et lit le résultat à voix haute.

## Fonctionnalités

- **Texte → Braille** : conversion d'un texte saisi en caractères braille Unicode (⠃⠗⠁⠊⠇⠇⠑)
- **Braille → Texte** : conversion inverse
- **Import de fichier** : traduction d'un fichier `.txt` complet, avec contrôle du type de fichier
- **Lecture vocale** : synthèse vocale du texte (pyttsx3)
- **En préparation** : reconnaissance du braille à partir d'une photo (`app/modules/image_processor.py`)

## Technologies

Python · Flask (blueprints, templates Jinja) · HTML / CSS / JavaScript · pyttsx3

## Installation

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python run.py
```

Puis ouvrir http://127.0.0.1:5000 dans le navigateur.

## Organisation du code

| Fichier | Rôle |
| --- | --- |
| `run.py` | Point d'entrée de l'application |
| `app/__init__.py` | Création de l'application Flask |
| `app/routes.py` | Routes : traduction, conversion inverse, lecture vocale, import de fichier |
| `app/modules/braille_translator.py` | Tables de correspondance et fonctions de traduction |
| `app/modules/tts_engine.py` | Synthèse vocale |
| `app/templates/index.html`, `app/static/` | Interface utilisateur |

## Pistes d'amélioration

- Ajouter les chiffres, la ponctuation et les lettres accentuées du braille français
- Reconnaissance du braille par caméra (traitement d'image)
- Tests unitaires des fonctions de traduction
