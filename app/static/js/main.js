// Fait défiler doucement vers le résultat après soumission du formulaire
document.addEventListener("DOMContentLoaded", function () {

    // Récupère les deux boîtes de résultat
    var resultBraille = document.getElementById("result-braille");
    var resultTexte   = document.getElementById("result-texte");

    // Si un résultat Braille est visible, on défile vers lui
    if (resultBraille && resultBraille.classList.contains("visible")) {
        resultBraille.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    // Si un résultat texte est visible, on défile vers lui
    if (resultTexte && resultTexte.classList.contains("visible")) {
        resultTexte.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    // Efface le champ input si la page revient avec un résultat
    var inputTexte   = document.getElementById("input-texte");
    var inputBraille = document.getElementById("input-braille");

    if (resultBraille && resultBraille.classList.contains("visible") && inputTexte) {
        inputTexte.value = "";
    }

    if (resultTexte && resultTexte.classList.contains("visible") && inputBraille) {
        inputBraille.value = "";
    }

});