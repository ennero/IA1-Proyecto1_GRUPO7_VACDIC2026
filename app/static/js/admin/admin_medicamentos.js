const DEFS = [
  { nombre: "med_id", etiqueta: "Identificador", ayuda: "paracetamol_500" },
  { nombre: "nombre", etiqueta: "Nombre comercial y presentación" },
  { nombre: "principio_activo", etiqueta: "Principio activo", ayuda: "paracetamol" },
  { nombre: "familia", etiqueta: "Familia", ayuda: "analgesico_antipiretico" },
  { nombre: "indicaciones", etiqueta: "Indicaciones (ID de enfermedad)", csv: true, ayuda: "dengue, influenza" },
  { nombre: "contraindicaciones", grupo: "condiciones", etiqueta: "Contraindicaciones", csv: true, ayuda: "embarazo, asma" },
  { nombre: "interacciones", grupo: "sustancias", etiqueta: "Interacciones (sustancias)", csv: true, ayuda: "warfarina" },
  { nombre: "edad_minima", etiqueta: "Edad mínima (años)", tipo: "number", min: 0, opcional: true },
  { nombre: "dosis_referencia", etiqueta: "Dosis de referencia", tipo: "area", opcional: true },
  { nombre: "mg_por_kg", etiqueta: "Dosis (mg por kg)", tipo: "number", paso: "0.1", opcional: true },
  { nombre: "maximo_mg", etiqueta: "Máximo diario (mg)", tipo: "number", paso: "1", opcional: true },
];

function fichaMedicamento(m, conocidos, enfermedades, eliminar) {
  const valores = m ? {
    ...m, mg_por_kg: m.dosis_mg_kg?.mg_por_kg, maximo_mg: m.dosis_mg_kg?.maximo_mg,
  } : {};
  const defs = DEFS.map(d => ({ ...d, soloLectura: m && d.nombre === "med_id" }));
  const campos = defs.map(d => d.nombre === "indicaciones"
    ? entradaDeChips({ ...d, valores: valores.indicaciones, restringido: true,
        sugerencias: enfermedades.map(e => ({ id: e.enfermedad, nombre: e.nombre })),
        crear: enlaceCatalogo("enfermedades") })
    : campoClinico(d, valores[d.nombre], conocidos));
  const grupo = "medicamento-" + ++secuencia;
  const f = el("form", { clase: "admin-formulario" },
    pliegue(grupo, "Datos del medicamento", el("div", { clase: "admin-formulario ficha-medicamento" }, campos.slice(0,4)), true),
    pliegue(grupo, "Indicaciones y restricciones", el("div", { clase: "admin-formulario" }, campos.slice(4,8))),
    pliegue(grupo, "Dosis de referencia", el("div", { clase: "admin-formulario" }, campos.slice(8))),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, m ? "Guardar cambios" : "Crear medicamento"),
      m && el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: eliminar }, "Eliminar")));
  f.datos = () => {
    const { mg_por_kg, maximo_mg, ...datos } = leerFormulario(f, defs);
    return { ...datos, dosis_mg_kg: mg_por_kg !== null && maximo_mg !== null ? { mg_por_kg, maximo_mg } : null };
  };
  return f;
}
