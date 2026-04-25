# Dictionnaire texte → Braille
BRAILLE_ALPHABET = {
    'a': '⠁', 'b': '⠃', 'c': '⠉', 'd': '⠙', 'e': '⠑',
    'f': '⠋', 'g': '⠛', 'h': '⠓', 'i': '⠊', 'j': '⠚',
    'k': '⠅', 'l': '⠇', 'm': '⠍', 'n': '⠝', 'o': '⠕',
    'p': '⠏', 'q': '⠟', 'r': '⠗', 's': '⠎', 't': '⠞',
    'u': '⠥', 'v': '⠧', 'w': '⠺', 'x': '⠭', 'y': '⠽',
    'z': '⠵',
    ' ': ' '
}

# Dictionnaire inverse : Braille → texte
BRAILLE_INVERSE = {v: k for k, v in BRAILLE_ALPHABET.items()}

def translate_to_braille(text):
    text = text.lower()
    resultat = ""
    for caractere in text:
        if caractere in BRAILLE_ALPHABET:
            resultat += BRAILLE_ALPHABET[caractere]
        else:
            resultat += caractere
    return resultat

def translate_to_text(braille_text):
    resultat = ""
    for caractere in braille_text:
        if caractere in BRAILLE_INVERSE:
            resultat += BRAILLE_INVERSE[caractere]
        else:
            resultat += caractere  # caractère inconnu gardé tel quel
    return resultat