// Seleccionamos el botón y añadimos el evento de clic
document.getElementById('calcBtn').addEventListener('click', () => {
    // Calculamos el tamaño aproximado del HTML en bytes
    const bytes = new Blob([document.documentElement.innerHTML]).size;
    
    // Cálculo estimado: 1 KB = ~0.0002 g de CO2
    const co2 = (bytes / 1024 * 0.0002).toFixed(4);
    
    // Mostramos el resultado en pantalla
    document.getElementById('resultado').innerHTML = 
        `El tamaño de la estructura base es de aprox. <strong>${(bytes / 1024).toFixed(2)} KB</strong>.<br>
         Emitimos unos <strong>${co2} g de CO2</strong> por visita. ¡Super eficiente!`;
});