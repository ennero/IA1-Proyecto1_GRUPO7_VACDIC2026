// Al volver con "Atrás" el navegador puede restaurar la página con el botón
// aún deshabilitado; lo reactivamos siempre que la página se muestra.
window.addEventListener('pageshow', function () {
  iniciando = false;
  document.querySelectorAll('.iniciar').forEach(function (boton) {
    boton.disabled = false;
  });
});

const errorInicio = document.getElementById('error-inicio');
let iniciando = false;
document.querySelectorAll('.iniciar').forEach(function (boton) {
  boton.addEventListener('click', async function () {
    if (iniciando) return;
    iniciando = true;
    errorInicio.hidden = true;
    let casoId = boton.dataset.caso;
    if (boton.id === 'caso-aleatorio') {
      const tarjetas = document.querySelectorAll('.lista-casos > [data-caso]');
      casoId = tarjetas[Math.floor(Math.random() * tarjetas.length)].dataset.caso;
    }
    boton.disabled = true;
    try {
      const resp = await fetch('/api/consultas', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ caso_id: casoId })
      });
      const json = await resp.json();
      if (json.ok) {
        window.location = '/consulta/' + json.data.consulta_id;
        return;
      }
      errorInicio.textContent = json.error || 'No se pudo iniciar la consulta.';
    } catch (e) {
      errorInicio.textContent = 'No se pudo iniciar la consulta. Inténtalo de nuevo.';
    }
    errorInicio.hidden = false;
    iniciando = false;
    boton.disabled = false;
  });
});
