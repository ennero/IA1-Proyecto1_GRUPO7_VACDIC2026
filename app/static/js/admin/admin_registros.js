/* Registros clínicos: síntomas, pruebas, antecedentes y declaraciones de todos
   los casos. Usa la API por caso (/api/admin/casos/<id>/<seccion>); no decide
   nada: lo valida y lo guarda el backend. */

const TIPOS_REGISTRO = [
  {
    clave: "sintomas", titulo: "Síntomas y signos", singular: "síntoma o signo",
    seccion: "evidencias", id: "evidencia_id", minimo: 10,
    filtro: (x) => x.tipo !== "prueba",
    defs: () => [
      { nombre: "evidencia_id", etiqueta: "Identificador", ayuda: "dolor_retroocular" },
      { nombre: "tipo", etiqueta: "Tipo", tipo: "select", opciones: OP.tipos_evidencia.filter((t) => t !== "prueba") },
      { nombre: "estado", etiqueta: "Estado", tipo: "select", opciones: OP.estados },
      { nombre: "dia", etiqueta: "Día de inicio", tipo: "number", min: 1, opcional: true },
      { nombre: "texto", etiqueta: "Texto visible", opcional: true },
    ],
    columnas: ["evidencia_id", "tipo", "estado", "dia", "texto"],
  },
  {
    clave: "pruebas", titulo: "Pruebas", singular: "prueba",
    seccion: "evidencias", id: "evidencia_id", minimo: 10,
    filtro: (x) => x.tipo === "prueba", fijo: { tipo: "prueba" },
    defs: () => [
      { nombre: "evidencia_id", etiqueta: "Identificador", ayuda: "prueba_ns1_negativa" },
      { nombre: "estado", etiqueta: "Estado", tipo: "select", opciones: OP.estados },
      { nombre: "dia", etiqueta: "Día de inicio", tipo: "number", min: 1, opcional: true },
      { nombre: "texto", etiqueta: "Nombre visible de la prueba", opcional: true },
      { nombre: "resultado", etiqueta: "Resultado que verá el usuario", tipo: "area" },
    ],
    columnas: ["evidencia_id", "estado", "dia", "texto", "resultado"],
  },
  {
    clave: "antecedentes", titulo: "Antecedentes", singular: "antecedente",
    seccion: "antecedentes", id: "antecedente_id", minimo: 5,
    defs: () => [
      { nombre: "antecedente_id", etiqueta: "Identificador", ayuda: "viaje_zona_endemica" },
      { nombre: "tipo", etiqueta: "Tipo", tipo: "select", opciones: OP.tipos_antecedente },
      { nombre: "texto", etiqueta: "Texto visible", opcional: true },
    ],
    columnas: ["antecedente_id", "tipo", "texto"],
  },
  {
    clave: "declaraciones", titulo: "Declaraciones", singular: "declaración",
    seccion: "declaraciones", id: "declaracion_id", minimo: 5,
    defs: () => [
      { nombre: "declaracion_id", etiqueta: "Identificador", ayuda: "decl_niega_viaje" },
      { nombre: "emisor", etiqueta: "Emisor", tipo: "select", opciones: OP.emisores },
      { nombre: "sobre", etiqueta: "Sobre (evidencia o antecedente del caso)" },
      { nombre: "valor", etiqueta: "Valor", tipo: "select", opciones: OP.valores },
      { nombre: "texto", etiqueta: "Lo que dice", tipo: "area", opcional: true },
    ],
    columnas: ["declaracion_id", "emisor", "sobre", "valor", "texto"],
  },
];

const ETIQUETA_COLUMNA = {
  evidencia_id: "Identificador", antecedente_id: "Identificador", declaracion_id: "Identificador",
  tipo: "Tipo", estado: "Estado", dia: "Día", texto: "Texto", resultado: "Resultado",
  emisor: "Emisor", sobre: "Sobre", valor: "Valor",
};

const pestana = REGISTRO_INICIAL;
let casos = [];
let registros = [];            // filas con caso_id y caso_titulo
let sugerencias = {};          // por caso: evidencias y antecedentes (para "sobre")
let conocidos = { evidencias: [], antecedentes: [] };
let filtroCaso = "";
let editando = null;

const tipoActual = () => TIPOS_REGISTRO.find((t) => t.clave === pestana);
const rutaCaso = (casoId) => `/api/admin/casos/${encodeURIComponent(casoId)}`;

async function cargar() {
  const tipo = tipoActual();
  casos = await api("/api/admin/casos");
  conocidos = await api("/api/admin/ids-conocidos");
  const porCaso = await Promise.all(casos.map(async (c) => {
    const filas = await api(`${rutaCaso(c.caso_id)}/${tipo.seccion}`);
    return filas.filter(tipo.filtro || (() => true))
      .map((f) => ({ ...f, caso_id: c.caso_id, caso_titulo: c.titulo }));
  }));
  registros = porCaso.flat();
  sugerencias = {};
  if (tipo.clave === "declaraciones") {
    await Promise.all(casos.map(async (c) => {
      const [ev, an] = await Promise.all([
        api(`${rutaCaso(c.caso_id)}/evidencias`), api(`${rutaCaso(c.caso_id)}/antecedentes`)]);
      sugerencias[c.caso_id] = [
        { titulo: "Evidencias del caso", items: ev.map((e) => ({ id: e.evidencia_id, nombre: e.texto || "" })) },
        { titulo: "Antecedentes del caso", items: an.map((a) => ({ id: a.antecedente_id, nombre: a.texto || "" })) },
      ];
    }));
  }
}

async function recargar(mensaje) {
  await cargar();
  editando = null;
  dibujar();
  if (mensaje) aviso(mensaje);
}

function dibujarListado() {
  const tipo = tipoActual();
  const visibles = registros.filter((r) => !filtroCaso || r.caso_id === filtroCaso);
  const filtro = el("label", { clase: "campo", for: "filtro-caso" }, el("span", {}, "Filtrar por caso"),
    el("select", { id: "filtro-caso", onchange: (ev) => { filtroCaso = ev.target.value; dibujarListado(); } },
      el("option", { value: "" }, "Todos los casos"),
      casos.map((c) => el("option", { value: c.caso_id, selected: c.caso_id === filtroCaso }, c.titulo))));
  const cuerpo = visibles.length
    ? el("div", { clase: "tabla-scroll" }, el("table", { clase: "admin-tabla" },
      el("thead", {}, el("tr", {}, el("th", {}, "Caso"),
        tipo.columnas.map((c) => el("th", {}, ETIQUETA_COLUMNA[c])), el("th", {}, ""))),
      el("tbody", {}, visibles.map((r) => el("tr", {},
        el("td", {}, r.caso_titulo),
        tipo.columnas.map((c) => el("td", {}, r[c] ?? "")),
        el("td", {},
          el("button", { clase: "boton-admin", type: "button", onclick: () => { editando = r; dibujarEditor(); document.getElementById("editor").scrollIntoView({ behavior: "smooth", block: "start" }); } }, "Editar"), " ",
          el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => eliminar(r) }, "Eliminar")))))))
    : el("p", { clase: "cuerpo-vacio" }, `No hay ${tipo.titulo.toLowerCase()} registrados${filtroCaso ? " en este caso" : ""}.`);
  document.getElementById("listado").replaceChildren(
    el("h3", {}, `${tipo.titulo} (${visibles.length})`), casos.length ? filtro : null, cuerpo);
}

function eliminar(fila) {
  const tipo = tipoActual();
  if (!confirm(`¿Eliminar ${tipo.singular} «${fila[tipo.id]}» del caso ${fila.caso_titulo}?`)) return;
  intentar(async () => {
    await api(`${rutaCaso(fila.caso_id)}/${tipo.seccion}/${encodeURIComponent(fila[tipo.id])}`, "DELETE");
    await recargar(`${tipo.singular[0].toUpperCase()}${tipo.singular.slice(1)} eliminado.`);
  });
}

function dibujarEditor() {
  const tipo = tipoActual();
  const defs = tipo.defs();
  const casoInicial = editando ? editando.caso_id : (filtroCaso || (casos[0] && casos[0].caso_id) || "");
  const selCaso = campo({ nombre: "caso_id", etiqueta: "Caso", tipo: "select",
    opciones: casos.map((c) => [c.caso_id, c.titulo]) }, casoInicial);
  const controlCaso = selCaso.querySelector("select");
  if (editando) controlCaso.disabled = true;   // un registro no cambia de caso

  let existentes = null, campoSobre = null;
  if (!editando && (tipo.seccion === "evidencias" || tipo.seccion === "antecedentes")) {
    const lista = conocidos[tipo.seccion].filter((x) =>
      tipo.clave === "pruebas" ? x.tipo === "prueba"
        : tipo.clave === "sintomas" ? x.tipo !== "prueba" : true);
    existentes = selectorExistentes({
      titulo: `Elegir ${tipo.singular} existente`, etiqueta: "Elegir de los ya existentes…", lista,
      usados: () => new Set(registros.filter((r) => r.caso_id === controlCaso.value).map((r) => r[tipo.id])),
      alElegir: (x) => rellenarDesdeExistente(f, tipo.id, x),
    });
  }
  const campos = defs.map((d) => {
    const valor = editando ? editando[d.nombre] : (d.tipo === "select" ? undefined : "");
    const def = { ...d, soloLectura: editando && d.nombre === tipo.id };
    if (d.nombre === tipo.id && (tipo.seccion === "evidencias" || tipo.seccion === "antecedentes")) {
      return campoConSugerencias(def, valor, conocidos[tipo.seccion], true);
    }
    if (tipo.clave === "declaraciones" && d.nombre === "sobre") {
      campoSobre = campoSelectAgrupado(def, valor, sugerencias[casoInicial] || []);
      return campoSobre;
    }
    return campo(def, valor);
  });
  controlCaso.addEventListener("change", () => {
    if (existentes) existentes.refrescar();
    if (campoSobre) campoSobre.llenar(sugerencias[controlCaso.value] || [], "");
  });

  const f = el("form", { clase: "admin-formulario" }, selCaso, existentes, campos,
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, editando ? "Guardar cambios" : `Agregar ${tipo.singular}`),
      editando && el("button", { clase: "boton-admin", type: "button", onclick: () => { editando = null; dibujarEditor(); } }, "Cancelar")));
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      const datos = { ...leerFormulario(f, defs), ...(tipo.fijo || {}) };
      const casoId = controlCaso.value;
      if (!casoId) throw new Error("Elige el caso al que pertenece el registro.");
      if (editando) {
        await api(`${rutaCaso(casoId)}/${tipo.seccion}/${encodeURIComponent(editando[tipo.id])}`, "PUT", datos);
      } else {
        await api(`${rutaCaso(casoId)}/${tipo.seccion}`, "POST", datos);
      }
      await recargar(editando ? "Cambios guardados." : "Registro agregado.");
    });
  });

  document.getElementById("editor").replaceChildren(
    el("h3", {}, editando ? `Editar ${tipo.singular}` : `Nuevo ${tipo.singular}`),
    casos.length ? f : el("p", { clase: "cuerpo-vacio" }, "Primero crea un caso en la pestaña Casos clínicos."));
}

function dibujar() {
  dibujarListado();
  dibujarEditor();
}

intentar(async () => { await cargar(); dibujar(); });
