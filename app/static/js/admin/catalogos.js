/* Las altas relacionadas usan la misma ficha que el catálogo y devuelven
   el registro al formulario de origen sin perder su borrador. */
const catalogos = {
  enfermedades: { clave: "enfermedad", alta: "Nueva enfermedad", ficha: fichaEnfermedad, otro: "medicamentos" },
  medicamentos: { clave: "med_id", alta: "Nuevo medicamento", ficha: fichaMedicamento, otro: "enfermedades" },
};

async function formularioCatalogo(tipo, actual, eliminar) {
  const cfg = catalogos[tipo];
  const [conocidos, opciones] = await Promise.all([
    api("/api/admin/ids-conocidos"), api("/api/admin/" + cfg.otro),
  ]);
  const f = cfg.ficha(actual, conocidos, opciones, eliminar);
  f.addEventListener("invalid", ev => {
    const seccion = ev.target.closest("details");
    if (seccion) seccion.open = true;
  }, true);
  return f;
}

function enlaceCatalogo(tipo) {
  const cfg = catalogos[tipo];
  return {
    titulo: cfg.alta,
    async abrir(alCrear) {
      const f = await formularioCatalogo(tipo, null);
      const dialogo = ventana(cfg.alta, f);
      alGuardar(f, async () => {
        const item = await api("/api/admin/" + tipo, "POST", f.datos());
        dialogo.close();
        await alCrear({ id: item[cfg.clave], nombre: item.nombre });
      });
    },
  };
}

function iniciarCatalogo(tipo) {
  const cfg = catalogos[tipo];
  const ruta = "/api/admin/" + tipo;
  const filtro = document.getElementById("filtro");
  const editor = document.getElementById("editor");
  let lista = [], activo, turno = 0;

  function pintar() {
    const texto = normalizarBusqueda(filtro.value);
    const visibles = lista.filter(m => [m.nombre, m[cfg.clave], m.principio_activo, m.familia]
      .some(v => v && normalizarBusqueda(v).includes(texto)));
    document.getElementById("conteo").textContent = visibles.length + " de " + lista.length + " " + tipo;
    document.getElementById("lista").replaceChildren(...visibles.map(m =>
      el("li", {}, el("button", {
        clase: "boton-admin" + (activo === m[cfg.clave] ? " activo" : ""), type: "button",
        onclick: () => intentar(() => abrir(m[cfg.clave])),
      }, m.nombre, el("span", { clase: "meta-lista" },
        m.principio_activo || m.casos + " casos · " + m.medicamentos + " medicamentos")))));
  }

  async function cargar(id) {
    lista = await api(ruta);
    await abrir(id || lista[0]?.[cfg.clave]);
  }

  async function abrir(id) {
    const revision = ++turno;
    if (!id) {
      pintar();
      editor.replaceChildren(el("p", { clase: "cuerpo-vacio" }, "Todavía no hay registros."));
      return;
    }
    const url = ruta + "/" + id;
    const m = await api(url);
    const f = await formularioCatalogo(tipo, m, () => intentar(async () => {
      if (!confirm("¿Eliminar «" + m.nombre + "» del catálogo? No se puede deshacer.")) return;
      await api(url, "DELETE");
      await cargar();
      aviso("Registro eliminado.");
    }));
    if (turno !== revision) return;
    activo = id;
    pintar();
    alGuardar(f, async () => {
      const abierto = [...f.children].findIndex(x => x.open);
      await api(url, "PUT", f.datos());
      if (turno !== revision) return;
      await cargar(id);
      const seccion = editor.querySelector("form")?.children[abierto];
      if (seccion) seccion.open = true;
      aviso("Cambios guardados.");
    });
    editor.replaceChildren(el("h3", {}, m.nombre + " · " + id), f);
    if (m.advertencias?.length) editor.append(el("ul", { clase: "advertencias", role: "status" },
      m.advertencias.map(a => el("li", {}, a))));
  }

  document.querySelector("[data-alta]").onclick = () => intentar(() =>
    enlaceCatalogo(tipo).abrir(async item => {
      filtro.value = "";
      await cargar(item.id);
      aviso("Registro creado.");
    }));
  filtro.addEventListener("input", pintar);
  intentar(() => cargar());
}
