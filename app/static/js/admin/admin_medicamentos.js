const DEFS = [
  { nombre: "med_id", etiqueta: "Identificador", ayuda: "paracetamol_500" },
  { nombre: "nombre", etiqueta: "Nombre comercial y presentación" },
  { nombre: "principio_activo", etiqueta: "Principio activo", ayuda: "paracetamol" },
  { nombre: "familia", etiqueta: "Familia", ayuda: "analgesico_antipiretico" },
  { nombre: "indicaciones", etiqueta: "Indicaciones (ID de enfermedad)", csv: true, ayuda: "dengue, influenza" },
  { nombre: "contraindicaciones", etiqueta: "Contraindicaciones", csv: true, ayuda: "embarazo, asma" },
  { nombre: "interacciones", etiqueta: "Interacciones (sustancias)", csv: true, ayuda: "warfarina" },
  { nombre: "edad_minima", etiqueta: "Edad mínima (años)", tipo: "number", min: 0, opcional: true },
  { nombre: "dosis_referencia", etiqueta: "Dosis de referencia", tipo: "area", opcional: true },
  { nombre: "mg_por_kg", etiqueta: "Dosis (mg por kg)", tipo: "number", paso: "0.1", opcional: true },
  { nombre: "maximo_mg", etiqueta: "Máximo diario (mg)", tipo: "number", paso: "1", opcional: true },
];
let medicamentos = [];
let actual = null;

function coincide(m, texto) {
  const t = texto.trim().toLowerCase();
  return !t || [m.nombre, m.principio_activo, m.familia, m.med_id]
    .some((v) => String(v).toLowerCase().includes(t));
}

function dibujarLista() {
  const texto = document.getElementById("filtro").value;
  const visibles = medicamentos.filter((m) => coincide(m, texto));
  document.getElementById("conteo").textContent =
    `${visibles.length} de ${medicamentos.length} medicamentos`;
  document.getElementById("lista").replaceChildren(...visibles.map((m) =>
    el("li", {}, el("button", {
      clase: "boton-admin" + (actual && actual.med_id === m.med_id ? " activo" : ""),
      type: "button", onclick: () => { actual = m; dibujar(); dibujarLista(); },
    }, m.nombre, el("span", { clase: "completo" }, m.principio_activo)))));
}

async function cargar() {
  medicamentos = await api("/api/admin/medicamentos");
  dibujarLista();
}

function dibujar() {
  const m = actual;
  const valores = m ? {
    ...m, indicaciones: m.indicaciones.join(", "), contraindicaciones: m.contraindicaciones.join(", "),
    interacciones: m.interacciones.join(", "),
    mg_por_kg: m.dosis_mg_kg ? m.dosis_mg_kg.mg_por_kg : "", maximo_mg: m.dosis_mg_kg ? m.dosis_mg_kg.maximo_mg : "",
  } : {};
  const defs = DEFS.map((d) => ({ ...d, soloLectura: m && d.nombre === "med_id" }));
  const f = el("form", { clase: "admin-formulario ficha-medicamento" }, defs.map((d) => campo(d, valores[d.nombre])),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, m ? "Guardar cambios" : "Crear medicamento"),
      m && el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: eliminar }, "Eliminar")));
  f.addEventListener("submit", (ev) => {
    ev.preventDefault();
    intentar(async () => {
      const d = leerFormulario(f, DEFS);
      const cuerpo = { ...d, dosis_mg_kg: d.mg_por_kg !== null && d.maximo_mg !== null
        ? { mg_por_kg: d.mg_por_kg, maximo_mg: d.maximo_mg } : null };
      delete cuerpo.mg_por_kg; delete cuerpo.maximo_mg;
      actual = m ? await api(`/api/admin/medicamentos/${m.med_id}`, "PUT", cuerpo)
                 : await api("/api/admin/medicamentos", "POST", cuerpo);
      await cargar(); dibujar();
      aviso(m ? "Medicamento actualizado." : "Medicamento creado.");
    });
  });
  document.getElementById("editor").replaceChildren(
    el("h3", {}, m ? `${m.nombre} · ${m.med_id}` : "Nuevo medicamento"), f);
}

function eliminar() {
  if (!confirm(`¿Eliminar ${actual.med_id} del catálogo? No se puede deshacer.`)) return;
  intentar(async () => {
    await api(`/api/admin/medicamentos/${actual.med_id}`, "DELETE");
    actual = null; await cargar(); dibujar(); aviso("Medicamento eliminado.");
  });
}

document.getElementById("nuevo").addEventListener("click", () => { actual = null; dibujar(); dibujarLista(); });
document.getElementById("filtro").addEventListener("input", dibujarLista);
intentar(async () => { await cargar(); dibujar(); });
