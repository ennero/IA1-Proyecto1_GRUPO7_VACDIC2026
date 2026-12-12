const OP = JSON.parse(document.getElementById("opciones").textContent);
const DEF_CASO = [
  { nombre: "titulo", etiqueta: "Título" },
  { nombre: "motivo", etiqueta: "Motivo de consulta", tipo: "area" },
  { nombre: "dificultad", etiqueta: "Dificultad", tipo: "select", opciones: OP.dificultades },
  { nombre: "dias_evolucion", etiqueta: "Días de evolución", tipo: "number", min: 0, opcional: true },
];
const DEF_PACIENTE = [
  { nombre: "nombre", etiqueta: "Nombre" },
  { nombre: "edad", etiqueta: "Edad (años)", tipo: "number", min: 0 },
  { nombre: "peso_kg", etiqueta: "Peso (kg)", tipo: "number", paso: "0.1", min: 1 },
  { nombre: "sexo", etiqueta: "Sexo", tipo: "select", opciones: [["f", "Femenino"], ["m", "Masculino"]] },
  { nombre: "embarazo", etiqueta: "Embarazo", tipo: "select", opciones: OP.embarazos },
  { nombre: "alergias", etiqueta: "Alergias (ids separados por coma)", csv: true, ayuda: "aine, penicilinas" },
  { nombre: "enfermedades_cronicas", etiqueta: "Enfermedades crónicas", csv: true, ayuda: "asma, hipertension" },
  { nombre: "tratamientos_actuales", etiqueta: "Tratamiento actual", csv: true, ayuda: "enalapril" },
];
const SECCIONES = [
  { clave: "evidencias", titulo: "Evidencias (síntomas, signos y pruebas)", id: "evidencia_id", minimo: 10,
    defs: [
      { nombre: "evidencia_id", etiqueta: "Identificador", ayuda: "dolor_retroocular" },
      { nombre: "tipo", etiqueta: "Tipo", tipo: "select", opciones: OP.tipos_evidencia },
      { nombre: "estado", etiqueta: "Estado", tipo: "select", opciones: OP.estados },
      { nombre: "dia", etiqueta: "Día de inicio", tipo: "number", min: 1, opcional: true },
      { nombre: "texto", etiqueta: "Texto visible", opcional: true },
      { nombre: "resultado", etiqueta: "Resultado (solo pruebas)", tipo: "area", opcional: true },
    ] },
  { clave: "antecedentes", titulo: "Antecedentes y factores de riesgo", id: "antecedente_id", minimo: 5,
    defs: [
      { nombre: "antecedente_id", etiqueta: "Identificador", ayuda: "viaje_zona_endemica" },
      { nombre: "tipo", etiqueta: "Tipo", tipo: "select", opciones: OP.tipos_antecedente },
      { nombre: "texto", etiqueta: "Texto visible", opcional: true },
    ] },
  { clave: "declaraciones", titulo: "Declaraciones", id: "declaracion_id", minimo: 5,
    defs: [
      { nombre: "declaracion_id", etiqueta: "Identificador", ayuda: "decl_niega_viaje" },
      { nombre: "emisor", etiqueta: "Emisor", tipo: "select", opciones: OP.emisores },
      { nombre: "sobre", etiqueta: "Sobre (evidencia o antecedente)" },
      { nombre: "valor", etiqueta: "Valor", tipo: "select", opciones: OP.valores },
      { nombre: "texto", etiqueta: "Lo que dice", tipo: "area", opcional: true },
    ] },
];

let casoActual = null;
let enfermedades = [];
let conocidos = { evidencias: [], antecedentes: [] };

const base = () => `/api/admin/casos/${casoActual.caso_id}`;

async function cargarLista() {
  const casos = await api("/api/admin/casos");
  document.getElementById("form-nuevo").dispatchEvent(new Event("actualizar-portadas"));
  document.getElementById("lista-casos").replaceChildren(...casos.map((c) =>
    el("li", {}, el("button", {
      clase: "boton-admin" + (casoActual && casoActual.caso_id === c.caso_id ? " activo" : ""),
      type: "button", onclick: () => abrir(c.caso_id),
    }, c.titulo,
      el("span", { clase: c.faltantes.length ? "faltantes" : "completo" },
        c.faltantes.length ? `Falta: ${c.faltantes.join("; ")}` : "Cumple los mínimos")))));
}

async function abrir(casoId) {
  await intentar(async () => {
    conocidos = await api("/api/admin/ids-conocidos");
    casoActual = await api(`/api/admin/casos/${casoId}`);
    await cargarLista();
    dibujar();
  });
}

async function refrescar(mensaje) {
  conocidos = await api("/api/admin/ids-conocidos");
  casoActual = await api(`/api/admin/casos/${casoActual.caso_id}`);
  await cargarLista();
  dibujar();
  if (mensaje) aviso(mensaje);
}

function formularioNuevo() {
  const defs = [{ nombre: "caso_id", etiqueta: "Identificador del caso", ayuda: "caso_nuevo" }, ...DEF_CASO];
  const f = el("form", { clase: "admin-formulario", style: "grid-template-columns:1fr" },
    el("h3", {}, "Nuevo caso"), defs.map((d) => campo(d, d.nombre === "dificultad" ? "basico" : "")),
    el("div", { clase: "admin-botones" }, el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Crear caso")));
  selectorPortada(f, null);
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      const creado = await api("/api/admin/casos", "POST", { ...leerFormulario(f, defs), portada: f.elements.portada.value });
      f.reset();
      await abrir(creado.caso_id);
      aviso("Caso creado. Completa paciente, candidatas, evidencias, antecedentes y declaraciones.");
    });
  });
  const viejo = document.getElementById("form-nuevo");
  viejo.replaceWith(Object.assign(f, { id: "form-nuevo" }));
}

function bloqueDatos() {
  const f = el("form", { clase: "admin-formulario" }, DEF_CASO.map((d) => campo(d, casoActual[d.nombre])),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Guardar datos del caso"),
      el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: eliminarCaso }, "Eliminar caso")));
  selectorPortada(f, casoActual);
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      await api(base(), "PUT", { ...leerFormulario(f, DEF_CASO), portada: f.elements.portada.value });
      await refrescar("Datos del caso guardados.");
    });
  });
  return el("section", { clase: "panel" }, el("h3", {}, `${casoActual.titulo} · ${casoActual.caso_id}`), f);
}

function eliminarCaso() {
  if (!confirm(`¿Eliminar el caso ${casoActual.caso_id} con todos sus datos? No se puede deshacer.`)) return;
  intentar(async () => {
    await api(base(), "DELETE");
    casoActual = null;
    document.getElementById("editor").replaceChildren(el("p", { clase: "panel cuerpo-vacio" }, "Caso eliminado."));
    await cargarLista();
    aviso("Caso eliminado.");
  });
}

function bloquePaciente() {
  const p = casoActual.paciente || {};
  const valores = { ...p, alergias: (p.alergias || []).join(", "),
    enfermedades_cronicas: (p.enfermedades_cronicas || []).join(", "),
    tratamientos_actuales: (p.tratamientos_actuales || []).join(", ") };
  const f = el("form", { clase: "admin-formulario" }, DEF_PACIENTE.map((d) => campo(d, valores[d.nombre])),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, p.nombre ? "Guardar paciente" : "Registrar paciente")));
  // Sexo masculino: el embarazo no aplica, queda fijo y bloqueado.
  const selSexo = f.elements.sexo, selEmbarazo = f.elements.embarazo;
  const ajustarEmbarazo = () => {
    const masculino = selSexo.value === "m";
    if (masculino) selEmbarazo.value = "no_aplica";
    else if (selEmbarazo.value === "no_aplica") selEmbarazo.value = "no";
    selEmbarazo.disabled = masculino;
    selEmbarazo.title = masculino ? "No aplica: el paciente es de sexo masculino." : "";
  };
  selSexo.addEventListener("change", ajustarEmbarazo);
  if (selSexo.value === "m") ajustarEmbarazo();   // paciente ya guardado como masculino
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      await api(`${base()}/paciente`, "PUT", leerFormulario(f, DEF_PACIENTE));
      await refrescar("Paciente guardado.");
    });
  });
  return el("section", { clase: "panel admin-seccion" }, el("h3", {}, "Paciente"), f);
}

function bloqueCandidatas() {
  const usadas = new Set(casoActual.candidatas.map((c) => c.enfermedad));
  const libres = enfermedades.filter((e) => !usadas.has(e.enfermedad)).map((e) => [e.enfermedad, e.nombre]);
  const f = el("form", { clase: "admin-formulario" },
    campo({ nombre: "enfermedad", etiqueta: "Agregar enfermedad candidata", tipo: "select", opciones: libres }, ""),
    el("div", { clase: "admin-botones" }, el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Agregar")));
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      await api(`${base()}/candidatas`, "POST", { enfermedad: f.elements.enfermedad.value });
      await refrescar("Candidata agregada.");
    });
  });
  return el("section", { clase: "panel admin-seccion" },
    el("h3", {}, `Enfermedades candidatas (${casoActual.candidatas.length}/4 mínimo)`),
    el("table", { clase: "admin-tabla" }, el("tbody", {}, casoActual.candidatas.map((c) =>
      el("tr", {}, el("td", {}, c.nombre), el("td", {}, el("code", {}, c.enfermedad)),
        el("td", {}, el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => intentar(async () => {
          await api(`${base()}/candidatas/${c.enfermedad}`, "DELETE");
          await refrescar("Candidata eliminada.");
        }) }, "Quitar")))))), f);
}

function bloqueSeccion(sec) {
  const lista = casoActual[sec.clave];
  let editando = null;
  const contenedor = el("section", { clase: "panel admin-seccion" });
  const crearCampo = (d, valor) => {
    const def = { ...d, soloLectura: editando && d.nombre === sec.id };
    if (d.nombre === sec.id && (sec.clave === "evidencias" || sec.clave === "antecedentes")) {
      // Sugiere ids que ya existen y avisa si el id es nuevo (no influiría en el diagnóstico).
      return campoConSugerencias(def, valor, conocidos[sec.clave], true);
    }
    if (sec.clave === "declaraciones" && d.nombre === "sobre") {
      return campoSelectAgrupado(def, valor, [
        { titulo: "Evidencias del caso", items: casoActual.evidencias.map((e) => ({ id: e.evidencia_id, nombre: e.texto || "" })) },
        { titulo: "Antecedentes del caso", items: casoActual.antecedentes.map((a) => ({ id: a.antecedente_id, nombre: a.texto || "" })) },
      ]);
    }
    return campo(def, valor);
  };
  const dibujarForm = () => {
    const conExistentes = !editando && (sec.clave === "evidencias" || sec.clave === "antecedentes");
    const existentes = conExistentes ? selectorExistentes({
      titulo: sec.clave === "evidencias" ? "Elegir una evidencia existente" : "Elegir un antecedente existente",
      etiqueta: "Elegir de las ya existentes…",
      lista: conocidos[sec.clave],
      usados: () => new Set(lista.map((i) => i[sec.id])),
      alElegir: (x) => rellenarDesdeExistente(f, sec.id, x),
    }) : null;
    const f = el("form", { clase: "admin-formulario" }, existentes,
      sec.defs.map((d) => crearCampo(d, editando ? editando[d.nombre] : (d.tipo === "select" ? undefined : ""))),
      el("div", { clase: "admin-botones" },
        el("button", { clase: "boton-admin boton-primario", type: "submit" }, editando ? "Guardar cambios" : "Agregar"),
        editando && el("button", { clase: "boton-admin", type: "button", onclick: () => { editando = null; dibujarContenido(); } }, "Cancelar")));
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      intentar(async () => {
        const datos = leerFormulario(f, sec.defs);
        if (editando) await api(`${base()}/${sec.clave}/${editando[sec.id]}`, "PUT", datos);
        else await api(`${base()}/${sec.clave}`, "POST", datos);
        await refrescar(editando ? "Cambios guardados." : "Elemento agregado.");
      });
    });
    return f;
  };
  const dibujarContenido = () => {
    const cols = sec.defs.filter((d) => d.nombre !== "resultado");
    contenedor.replaceChildren(
      el("h3", {}, `${sec.titulo} (${lista.length}/${sec.minimo} mínimo)`),
      lista.length ? el("div", { clase: "tabla-scroll" }, el("table", { clase: "admin-tabla" },
        el("thead", {}, el("tr", {}, cols.map((d) => el("th", {}, d.etiqueta)), el("th", {}, ""))),
        el("tbody", {}, lista.map((item) => el("tr", {},
          cols.map((d) => el("td", {}, item[d.nombre] ?? "")),
          el("td", {},
            el("button", { clase: "boton-admin", type: "button", onclick: () => { editando = item; dibujarContenido(); } }, "Editar"), " ",
            el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => intentar(async () => {
              await api(`${base()}/${sec.clave}/${item[sec.id]}`, "DELETE");
              await refrescar("Elemento eliminado.");
            }) }, "Eliminar"))))))) : el("p", { clase: "cuerpo-vacio" }, "Todavía no hay elementos."),
      dibujarForm());
  };
  dibujarContenido();
  return contenedor;
}

function dibujar() {
  document.getElementById("editor").replaceChildren(
    bloqueDatos(), bloquePaciente(), bloqueCandidatas(), ...SECCIONES.map(bloqueSeccion));
}

intentar(async () => {
  enfermedades = await api("/api/admin/enfermedades");
  formularioNuevo();
  await cargarLista();
});
