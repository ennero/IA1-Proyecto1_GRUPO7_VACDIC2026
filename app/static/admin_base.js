/* Vista de la base de conocimiento. Todo el texto dinámico se inserta con
   textContent (helper el() de admin.js). */

const TIPOS = [
  ["casos", "Casos clínicos", "Casos que el usuario puede resolver: paciente, candidatas, evidencias, antecedentes y declaraciones."],
  ["enfermedades", "Enfermedades", "Conocimiento médico general: síntomas cardinales, criterios mínimos, factores de riesgo, exclusiones y complicaciones."],
  ["medicamentos", "Medicamentos", "Catálogo con indicaciones, contraindicaciones, interacciones, edad mínima y dosis de referencia."],
  ["evidencias", "Evidencias", "Síntomas, signos y pruebas que aparecen en los casos."],
  ["antecedentes", "Antecedentes", "Factores de riesgo y antecedentes que aparecen en los casos."],
  ["alarmas", "Síntomas de alarma", "Hallazgos ante los cuales el sistema recomienda referir al paciente a un médico."],
  ["reglas", "Reglas de inferencia", "Reglas de razonamiento que el motor cita al explicar un diagnóstico o una recomendación."],
];
const DIFICULTAD = { basico: "Básico", intermedio: "Intermedio", avanzado: "Avanzado" };

let datos = {};
let activo = (location.hash || "#casos").slice(1);
if (!TIPOS.some(([c]) => c === activo)) activo = "casos";

function normalizar(texto) {
  return String(texto || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function tarjeta(item) {
  const etiquetas = (item.etiquetas || []).map((e) => el("span", { clase: "chip-base" }, DIFICULTAD[e] || e));
  const cuerpo = [
    el("header", {},
      el("h3", {}, item.nombre),
      el("code", { clase: "id-base", title: "Identificador en Prolog" }, item.id)),
    etiquetas.length ? el("div", { clase: "chips-base" }, etiquetas) : null,
    item.resumen ? el("p", { clase: "resumen-base" }, item.resumen) : null,
  ];
  if (item.datos && item.datos.length) {
    cuerpo.push(el("details", { clase: "detalle-base" },
      el("summary", {}, "Ver detalle"),
      el("dl", {}, item.datos.map(([k, v]) => el("div", {}, el("dt", {}, k), el("dd", {}, v))))));
  }
  return el("article", { clase: "tarjeta-base" }, cuerpo);
}

function dibujarTabs() {
  document.getElementById("tabs").replaceChildren(...TIPOS.map(([clave, titulo]) =>
    el("button", {
      type: "button", role: "tab", "aria-selected": clave === activo ? "true" : "false",
      clase: "base-tab" + (clave === activo ? " activa" : ""),
      onclick: () => { activo = clave; location.hash = clave; dibujar(); },
    }, titulo, el("span", { clase: "base-tab-n" }, (datos[clave] || []).length))));
}

function dibujar() {
  dibujarTabs();
  const [, titulo, descripcion] = TIPOS.find(([c]) => c === activo);
  document.getElementById("descripcion").textContent = descripcion;
  const consulta = normalizar(document.getElementById("buscar").value.trim());
  const todos = datos[activo] || [];
  const visibles = consulta
    ? todos.filter((i) => normalizar([i.id, i.nombre, i.resumen, ...(i.etiquetas || []),
        ...(i.datos || []).flat()].join(" ")).includes(consulta))
    : todos;
  document.getElementById("conteo").textContent = consulta
    ? `${visibles.length} de ${todos.length} en «${titulo}»`
    : `${todos.length} elementos en «${titulo}»`;
  document.getElementById("elementos").replaceChildren(...(visibles.length
    ? visibles.map(tarjeta)
    : [el("p", { clase: "cuerpo-vacio" }, consulta ? "Ningún elemento coincide con la búsqueda." : "No hay elementos de este tipo.")]));
}

async function cargar() {
  datos = await api("/api/admin/base-conocimiento/detalle");
  dibujar();
  document.getElementById("actualizado").textContent = "Actualizado " +
    new Date().toLocaleTimeString("es", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
}

document.getElementById("buscar").addEventListener("input", dibujar);
document.getElementById("refrescar").addEventListener("click", () => intentar(cargar));
window.addEventListener("hashchange", () => {
  const nuevo = location.hash.slice(1);
  if (TIPOS.some(([c]) => c === nuevo) && nuevo !== activo) { activo = nuevo; dibujar(); }
});
intentar(cargar);
