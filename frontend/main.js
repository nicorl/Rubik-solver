document.getElementById('cubusForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);

    // Cambia la URL para que apunte a tu API en Render
    const res = await fetch('https://rubik-solver-wiry.onrender.com/resolver/', {
        method: 'POST',
        body: formData
    });

    const data = await res.json();
    if (data.solucion) {
        document.getElementById('resultado').innerText = "Secuencia: " + data.solucion;
    } else {
        document.getElementById('resultado').innerText = "Error: " + data.error;
    }
});