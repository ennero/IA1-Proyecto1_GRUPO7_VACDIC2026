const tipo = tipoRegistro(REGISTRO_INICIAL);
let casos = [];
let filtroCaso = "";
let pagina = 0;
const porPagina = 50;
const nuevo = document.getElementById("nuevo");
nuevo.textContent = altaRegistro(tipo);
nuevo.onclick = () => editar();
function editar(fila) {
  intentar(() => fichaRegistro(tipo, casos, fila?.caso_id || filtroCaso, fila, async (_, id) => {
    if (!fila || filtroCaso) {
      filtroCaso = id;
      pagina = 0;
    }
    await cargar();
  }));
}

function eliminar(fila) {
  if (!confirm("¿Eliminar «" + fila[tipo.id] + "» de " + fila.caso_titulo + "?")) return;
  intentar(async () => {
    await api(rutaCaso(fila.caso_id) + "/" + tipo.seccion + "/" + fila[tipo.id], "DELETE");
    await cargar();
    aviso("Registro eliminado.");
  });
}

function tabla() {
  const visibles = casos.filter(c => !filtroCaso || c.caso_id === filtroCaso)
    .flatMap(c => c.filas.filter(tipo.filtro || (() => true))
      .map(r => ({ ...r, caso_id: c.caso_id, caso_titulo: c.titulo })));
  const paginas = Math.ceil(visibles.length / porPagina);
  pagina = Math.max(0, Math.min(pagina, paginas - 1));
  const inicio = pagina * porPagina;
  const filas = visibles.slice(inicio, inicio + porPagina);
  const conteo = document.getElementById("conteo");
  conteo.replaceChildren(visibles.length + (visibles.length === 1 ? " registro" : " registros"));
  if (paginas > 1) {
    const paso = (texto, delta, disabled) => el("button", {
      type: "button", clase: "boton-admin", disabled,
      onclick: () => { pagina += delta; tabla(); },
    }, texto);
    conteo.append(paso("Anterior", -1, !pagina), (pagina + 1) + " / " + paginas,
      paso("Siguiente", 1, pagina + 1 === paginas));
  }
  const destino = document.getElementById("filas");
  destino.replaceChildren(tablaRegistros(["caso_titulo", ...tipo.columnas], filas, editar, eliminar));
}

async function cargar() {
  casos = await api("/api/admin/registros/" + tipo.seccion);
  const opciones = () => [{ id: "", nombre: "Todos los casos" },
    ...casos.map(c => ({ id: c.caso_id, nombre: c.titulo }))];
  document.getElementById("filtro").replaceChildren(referencia("Filtrar por caso", opciones, filtroCaso, id => {
    filtroCaso = id;
    pagina = 0;
    tabla();
  }));
  tabla();
  nuevo.disabled = false;
}
intentar(cargar);
