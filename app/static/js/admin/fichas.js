const OP = JSON.parse(document.getElementById("opciones").textContent);
const DEF_CASO = [
  { nombre: "titulo", etiqueta: "Título" },
  { nombre: "dificultad", etiqueta: "Dificultad", tipo: "select", opciones: OP.dificultades },
  { nombre: "dias_evolucion", etiqueta: "Días de evolución", tipo: "number", min: 0, opcional: true },
  { nombre: "motivo", etiqueta: "Motivo de consulta", tipo: "area" },
];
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

function nuevoCaso(alCrear) {
  const defs = [{ nombre: "caso_id", etiqueta: "Identificador del caso", ayuda: "caso_nuevo" }, ...DEF_CASO];
  const f = el("form", { id: "form-nuevo", clase: "admin-formulario" },
    defs.map(d => campo(d, d.nombre === "dificultad" ? "basico" : "")),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Crear caso")));
  selectorPortada(f, null);
  const dialogo = ventana("Nuevo caso", f);
  alGuardar(f, async () => {
    const creado = await api("/api/admin/casos", "POST", { ...leerFormulario(f, defs), portada: f.elements.portada.value });
    dialogo.close();
    await alCrear(creado);
    aviso("Caso creado. Completa los datos del expediente.");
  });
}

const rutaCaso = id => "/api/admin/casos/" + encodeURIComponent(id);
const tipoRegistro = clave => TIPOS_REGISTRO.find(t => t.clave === clave);
const altaRegistro = tipo => (["pruebas", "declaraciones"].includes(tipo.clave) ? "Nueva " : "Nuevo ") + tipo.singular;

/* En el expediente y en los listados se valida y se guarda con el mismo formulario. */
async function fichaRegistro(tipo, casos, inicial, fila, alGuardarRegistro, fijo = false) {
  const conocidos = await api("/api/admin/ids-conocidos");
  const defs = tipo.defs();
  let caso = casos.find(c => c.caso_id === inicial) || casos[0];
  let temas = [];
  const opciones = () => casos.map(c => ({ id: c.caso_id, nombre: c.titulo }));
  const selector = referencia("Caso", opciones, caso?.caso_id, cambiarCaso, elegir => [
    { nombre: "＋ Nuevo caso", accion: () => nuevoCaso(c => {
      casos.push({ ...c, filas: [] });
      elegir({ id: c.caso_id });
    }) },
  ], "caso_id");
  selector.classList.add("campo-ancho");
  selector.querySelector("input").disabled = Boolean(fila || fijo);

  function cambiarCaso(id) {
    caso = casos.find(c => c.caso_id === id);
    if (f.elements.sobre) intentar(cargarTemas);
  }
  function disponibles() {
    const usados = new Set(caso?.filas.map(x => x[tipo.id]));
    return conocidos[tipo.seccion].filter(x => !usados.has(x.id) && (!tipo.filtro || tipo.filtro(x)));
  }
  async function cargarTemas(actual) {
    temas = [];
    const control = f.elements.sobre;
    control.fijar("");
    control.disabled = true;
    if (!caso) return;
    const origen = caso;
    const datos = await api(rutaCaso(caso.caso_id));
    if (caso !== origen) return;
    temas = [
      ...datos.evidencias.map(e => ({ id: e.evidencia_id, nombre: e.texto || e.evidencia_id })),
      ...datos.antecedentes.map(a => ({ id: a.antecedente_id, nombre: a.texto || a.antecedente_id })),
    ];
    control.fijar(actual);
    control.disabled = false;
  }
  function altaTema(clave) {
    const sub = tipoRegistro(clave);
    return { nombre: "＋ " + altaRegistro(sub), accion: async () => {
      const filas = await api(rutaCaso(caso.caso_id) + "/" + sub.seccion);
      await fichaRegistro(sub, [{ ...caso, filas }], caso.caso_id, null,
        datos => cargarTemas(datos[sub.id]), true);
    } };
  }
  const campos = defs.map(d => {
    if (d.nombre === "sobre") {
      const ref = referencia(d.etiqueta, () => temas, null, null,
        () => ["sintomas", "pruebas", "antecedentes"].map(altaTema), "sobre");
      ref.classList.add("campo-ancho");
      return ref;
    }
    if (d.nombre !== tipo.id) return campo(d, fila?.[d.nombre]);
    const id = identificador({ ...d, soloLectura: Boolean(fila), etiqueta: "Identificador existente o nuevo" },
      fila?.[d.nombre], disponibles, x => {
        f.elements.texto.value = x.nombre || "";
        if (x.tipo && f.elements.tipo) f.elements.tipo.value = x.tipo;
      });
    id.classList.add("campo-ancho");
    return id;
  });
  const f = el("form", { clase: "admin-formulario" }, selector, campos,
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" },
        fila ? "Guardar cambios" : "Agregar " + tipo.singular)));
  if (f.elements.sobre) await cargarTemas(fila?.sobre);
  const dialogo = ventana(fila ? "Editar " + tipo.singular : altaRegistro(tipo), f);
  alGuardar(f, async () => {
    if (!caso) throw new Error("Selecciona o crea un caso.");
    const datos = { ...leerFormulario(f, defs), ...tipo.fijo };
    if (f.elements.sobre && !datos.sobre) throw new Error("Selecciona una evidencia o un antecedente.");
    const ruta = rutaCaso(caso.caso_id) + "/" + tipo.seccion;
    await api(fila ? ruta + "/" + fila[tipo.id] : ruta, fila ? "PUT" : "POST", datos);
    dialogo.close();
    await alGuardarRegistro(datos, caso.caso_id);
    aviso(fila ? "Cambios guardados." : "Registro agregado.");
  });
}

function tablaRegistros(columnas, filas, editar, borrar) {
  if (!filas.length) return el("p", { clase: "cuerpo-vacio" }, "No hay registros.");
  return el("div", { clase: "tabla-scroll" }, el("table", { clase: "admin-tabla" },
    el("thead", {}, el("tr", {}, columnas.map(c => el("th", {}, ETIQUETA_COLUMNA[c] || "Caso")), el("th", {}, "Acciones"))),
    el("tbody", {}, filas.map(fila => el("tr", {},
      columnas.map(c => el("td", {}, fila[c] ?? "")),
      el("td", {},
        el("button", { clase: "boton-admin", type: "button", onclick: () => editar(fila) }, "Editar"), " ",
        el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => borrar(fila) }, "Eliminar")))))));
}
