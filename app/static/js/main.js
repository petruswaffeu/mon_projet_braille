document.addEventListener("DOMContentLoaded", function () {

    // Défile vers le résultat visible au chargement
    var boites = document.querySelectorAll(".result-box.visible");
    if (boites.length > 0) {
        boites[boites.length - 1].scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
    }

    // Affiche le nom du fichier sélectionné
    var inputFichier = document.getElementById("fichier");
    if (inputFichier) {
        inputFichier.addEventListener("change", function () {
            var nom = this.files[0] ? this.files[0].name : "Aucun fichier";
            var label = this.previousElementSibling;
            if (label) {
                label.textContent = "📄 Fichier sélectionné : " + nom;
            }
        });
    }
});

// Envoie le texte au backend pour lecture vocale
function lireTexte(texte) {
    var boutons = document.querySelectorAll(".btn-speak");
    boutons.forEach(function(b) {
        b.textContent = "⏳ Lecture en cours...";
        b.disabled = true;
    });

    fetch("/speak", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ texte: texte })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        boutons.forEach(function(b) {
            b.textContent = "🔊 Lire à voix haute";
            b.disabled = false;
        });
    })
    .catch(function(erreur) {
        boutons.forEach(function(b) {
            b.textContent = "❌ Erreur";
            b.disabled = false;
        });
        console.error("Erreur :", erreur);
    });
}