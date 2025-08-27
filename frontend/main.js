document.getElementById('cubusForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const formData = new FormData(e.target);

    const res = await fetch('http://127.0.0.1:8000/resolver/', {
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
