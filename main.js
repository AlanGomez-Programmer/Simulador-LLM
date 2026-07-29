function tokenizar(texto) {
    const palabras = texto.toLowerCase().split(',');
    return palabras;
}

document.addEventListener("DOMContentLoaded", () => {

    // 1. Elementos del DOM
    const btnResultado = document.getElementById('btnResultado');
    const contenedorResultado = document.getElementById('resultados');

    const parrafoCorpus = document.querySelector('.corpus p');

    btnResultado.addEventListener('click', () => {
        
        let corpus = parrafoCorpus.textContent;
        
        const tokens = tokenizar(corpus);
        
        const tokensMostrar = document.createElement('div')

        tokensMostrar.textContent = tokens;
        contenedorResultado.appendChild(tokensMostrar);

    });

});

