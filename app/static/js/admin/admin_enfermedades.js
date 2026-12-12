/* CRUD de enfermedades. Todo el texto dinámico se inserta con textContent. */

let enfermedades = [];
let medicamentos = [];
let conocidos = { evidencias: [], antecedentes: [] };
let actual = null;            // enfermedad abierta (null = nueva)

const ID_VALIDO = /^[a-z][a-z0-9_]{0,59}$/;

/* La evidencia se escribe y el estado se elige con el selector Presente / Ausente.
   Por compatibilidad también se acepta "evidencia presente" escrito a mano. */
function parseExclusion(crudo, estadoElegido) {
  const texto = crudo.toLowerCase().trim();
  const completo = texto.match(/^([a-z][a-z0-9_]*)[\s:]+(presente|ausente)$/);
  if (completo) return { evidencia: completo[1], estado: completo[2] };
  if (!/^[a-z][a-z0-9_]*$/.test(texto)) {
    throw new Error("Escribe solo el identificador de la evidencia, por ejemplo: prueba_ns1_negativa");
  }
  return { evidencia: texto, estado: estadoElegido || "presente" };
}

function dibujarLista() {
  const texto = document.getElementById("filtro").value.trim().toLowerCase();
  const visibles = enfermedades.filter((e) =>
    !texto || e.nombre.toLowerCase().includes(texto) || e.enfermedad.includes(texto));
  document.getElementById("conteo").textContent = `${visibles.length} de ${enfermedades.length} enfermedades`;
  document.getElementById("lista").replaceChildren(...visibles.map((e) =>
    el("li", {}, el("button", {
      clase: "boton-admin" + (actual && actual.enfermedad === e.enfermedad ? " activo" : ""),
      type: "button", onclick: () => abrir(e.enfermedad),
    }, e.nombre, el("span", { clase: "meta-lista" },
      `${e.casos} caso(s) · ${e.medicamentos} medicamento(s)`)))));
}

async function cargarTodo() {
  [enfermedades, medicamentos, conocidos] = await Promise.all([
    api("/api/admin/enfermedades"), api("/api/admin/medicamentos"), api("/api/admin/ids-conocidos"),
  ]);
  dibujarLista();
}

async function abrir(id) {
  await intentar(async () => {
    await cargarTodo();
    actual = await api(`/api/admin/enfermedades/${id}`);
    dibujarLista();
    dibujar();
  });
}

function dibujar() {
  const e = actual;
  const nueva = !e;
  const datos = e || {
    enfermedad: "", nombre: "", sintomas_cardinales: [], evidencias_relacionadas: [],
    criterio_minimo: { evidencias: [], minimo: 1 }, factores_riesgo: [],
    evolucion: { dia_min: 1, dia_max: 7 }, exclusiones: [], complicaciones: [], medicamentos: [],
    advertencias: [],
  };
  const sugEv = conocidos.evidencias, sugAnt = conocidos.antecedentes, sugComp = conocidos.complicaciones || [];
  const sugMed = medicamentos.map((m) => ({ id: m.med_id, nombre: m.nombre }));
  const nombreMed = Object.fromEntries(sugMed.map((m) => [m.id, m.nombre]));

  const campoId = campo({ nombre: "enfermedad", etiqueta: "Identificador", ayuda: "dengue", soloLectura: !nueva }, datos.enfermedad);
  const campoNombre = campo({ nombre: "nombre", etiqueta: "Nombre" }, datos.nombre);
  const cardinales = entradaDeChips({ nombre: "cardinales", etiqueta: "Síntomas cardinales", valores: datos.sintomas_cardinales,
    sugerencias: sugEv, ayuda: "fiebre", nota: "Enter para agregar. Elige ids que ya existan para que se activen en los casos." });
  const relacionadas = entradaDeChips({ nombre: "relacionadas", etiqueta: "Otras evidencias relacionadas", valores: datos.evidencias_relacionadas,
    sugerencias: sugEv, ayuda: "cefalea", nota: "Las cardinales y las del criterio mínimo se incluyen solas." });
  const criterio = entradaDeChips({ nombre: "criterio", etiqueta: "Criterio mínimo: evidencias que cuentan", valores: datos.criterio_minimo.evidencias,
    sugerencias: sugEv, ayuda: "fiebre" });
  const campoMinimo = campo({ nombre: "minimo", etiqueta: "Mínimo de coincidencias", tipo: "number", min: 1 }, datos.criterio_minimo.minimo);
  const campoDiaMin = campo({ nombre: "dia_min", etiqueta: "Evolución típica: día mínimo", tipo: "number", min: 0 }, datos.evolucion.dia_min);
  const campoDiaMax = campo({ nombre: "dia_max", etiqueta: "Evolución típica: día máximo", tipo: "number", min: 0 }, datos.evolucion.dia_max);
  const factores = entradaDeChips({ nombre: "factores", etiqueta: "Factores de riesgo (antecedentes)", valores: datos.factores_riesgo,
    sugerencias: sugAnt, ayuda: "viaje_zona_endemica" });
  const exclusiones = entradaDeChips({ nombre: "exclusiones", etiqueta: "Se descarta si…", valores: datos.exclusiones,
    sugerencias: sugEv, ayuda: "prueba_ns1_negativa", parse: parseExclusion,
    selector: { etiqueta: "Estado de la evidencia", defecto: "presente",
      opciones: [["presente", "Presente"], ["ausente", "Ausente"]] },
    clave: (x) => `${x.evidencia}:${x.estado}`, mostrar: (x) => `${x.evidencia} (${x.estado})`,
    nota: "Escribe la evidencia, elige si debe estar presente o ausente y pulsa Agregar." });
  const complicaciones = entradaDeChips({ nombre: "complicaciones", etiqueta: "Complicaciones posibles", valores: datos.complicaciones,
    ayuda: "…o escribe una complicación nueva, p. ej. Dengue grave con signos de alarma",
    parse: (t) => {
      // Si coincide con una existente se reutiliza su id; si no, el servidor crea una nueva.
      const hallada = sugComp.find((c) => c.nombre.toLowerCase() === t.toLowerCase());
      return hallada ? { id: hallada.id, texto: hallada.nombre } : { texto: t };
    },
    existentes: { etiqueta: "Elegir una complicación existente…", lista: sugComp,
      aItem: (c) => ({ id: c.id, texto: c.nombre }) },
    clave: (x) => x.texto.toLowerCase(), mostrar: (x) => x.texto,
    nota: "Elige una existente de la lista o escribe una nueva y pulsa Agregar." });
  const meds = entradaDeChips({ nombre: "meds", etiqueta: "Medicamentos indicados", valores: datos.medicamentos,
    sugerencias: sugMed, ayuda: "…o escribe el id de un medicamento, p. ej. paracetamol_500",
    mostrar: (id) => (nombreMed[id] ? `${nombreMed[id]} (${id})` : id),
    existentes: { etiqueta: "Elegir un medicamento existente…", aItem: (m) => m.id,
      lista: sugMed.map((m) => ({ id: m.id, nombre: `${m.nombre} · ${m.id}` })) },
    nota: "Sin medicamentos, ante este diagnóstico el sistema refiere al médico." });

  const formulario = el("form", { clase: "admin-formulario", novalidate: true },
    campoId, campoNombre, cardinales, relacionadas, criterio, campoMinimo, campoDiaMin, campoDiaMax,
    factores, exclusiones, complicaciones, meds,
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, nueva ? "Crear enfermedad" : "Guardar cambios"),
      !nueva && el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: eliminar }, "Eliminar")));

  formulario.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      const cuerpo = {
        nombre: formulario.elements.nombre.value,
        sintomas_cardinales: cardinales.valor(),
        evidencias_relacionadas: relacionadas.valor(),
        criterio_minimo: { evidencias: criterio.valor(), minimo: numeroONulo(formulario.elements.minimo.value) },
        factores_riesgo: factores.valor(),
        evolucion: { dia_min: numeroONulo(formulario.elements.dia_min.value), dia_max: numeroONulo(formulario.elements.dia_max.value) },
        exclusiones: exclusiones.valor(),
        complicaciones: complicaciones.valor(),
        medicamentos: meds.valor(),
      };
      if (nueva) {
        const id = formulario.elements.enfermedad.value.trim();
        if (!ID_VALIDO.test(id)) throw new Error("El identificador debe ir en minúsculas, sin tildes ni espacios (letras, números y guion bajo).");
        actual = await api("/api/admin/enfermedades", "POST", { ...cuerpo, enfermedad: id });
      } else {
        actual = await api(`/api/admin/enfermedades/${actual.enfermedad}`, "PUT", cuerpo);
      }
      await cargarTodo();
      dibujar();
      aviso(nueva ? "Enfermedad creada." : "Enfermedad guardada.");
    });
  });

  const avisos = datos.advertencias.length
    ? el("ul", { clase: "advertencias", role: "status" }, datos.advertencias.map((a) => el("li", {}, a)))
    : null;
  document.getElementById("editor").replaceChildren(
    ...[el("h3", {}, nueva ? "Nueva enfermedad" : `${datos.nombre} · ${datos.enfermedad}`), avisos, formulario]
      .filter(Boolean));
}

function eliminar() {
  if (!confirm(`¿Eliminar la enfermedad ${actual.enfermedad} y todos sus datos? No se puede deshacer.`)) return;
  intentar(async () => {
    await api(`/api/admin/enfermedades/${actual.enfermedad}`, "DELETE");
    actual = null;
    await cargarTodo();
    dibujar();
    aviso("Enfermedad eliminada.");
  });
}

document.getElementById("nueva").addEventListener("click", () => { actual = null; dibujar(); dibujarLista(); });
document.getElementById("filtro").addEventListener("input", dibujarLista);
intentar(async () => { await cargarTodo(); dibujar(); });
