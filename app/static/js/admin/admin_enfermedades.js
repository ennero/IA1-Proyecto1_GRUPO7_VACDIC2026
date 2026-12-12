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

function fichaEnfermedad(e, conocidos, medicamentos, eliminar) {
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
  const criterio = entradaDeChips({ nombre: "criterio", etiqueta: "Criterio mínimo: evidencias que cuentan", valores: datos.criterio_minimo?.evidencias,
    sugerencias: sugEv, ayuda: "fiebre" });
  const campoMinimo = campo({ nombre: "minimo", etiqueta: "Mínimo de coincidencias", tipo: "number", min: 1 }, datos.criterio_minimo?.minimo ?? 1);
  const campoDiaMin = campo({ nombre: "dia_min", etiqueta: "Evolución típica: día mínimo", tipo: "number", min: 0 }, datos.evolucion?.dia_min ?? 1);
  const campoDiaMax = campo({ nombre: "dia_max", etiqueta: "Evolución típica: día máximo", tipo: "number", min: 0 }, datos.evolucion?.dia_max ?? 7);
  const factores = entradaDeChips({ nombre: "factores", etiqueta: "Factores de riesgo (antecedentes)", valores: datos.factores_riesgo,
    sugerencias: sugAnt, ayuda: "viaje_zona_endemica" });
  const exclusiones = entradaDeChips({ nombre: "exclusiones", etiqueta: "Se descarta si…", valores: datos.exclusiones,
    sugerencias: sugEv, ayuda: "prueba_ns1_negativa", parse: parseExclusion,
    selector: { etiqueta: "Estado de la evidencia", defecto: "presente",
      opciones: [["presente", "Presente"], ["ausente", "Ausente"]] },
    clave: (x) => `${x.evidencia}:${x.estado}`, mostrar: (x) => `${x.evidencia} (${x.estado})`,
    nota: "Elige el estado antes de seleccionar la evidencia." });
  const complicaciones = entradaDeChips({ nombre: "complicaciones", etiqueta: "Complicaciones posibles", valores: datos.complicaciones,
    ayuda: "Buscar o escribir una complicación",
    parse: (t) => {
      // Si coincide con una existente se reutiliza su id; si no, el servidor crea una nueva.
      const hallada = sugComp.find((c) => c.nombre.toLowerCase() === t.toLowerCase());
      return hallada ? { id: hallada.id, texto: hallada.nombre } : { texto: t };
    },
    sugerencias: sugComp, textoLibre: true,
    clave: (x) => x.texto.toLowerCase(), mostrar: (x) => x.texto,
    nota: "Elige una existente de la lista o escribe una nueva y pulsa Agregar." });
  const meds = entradaDeChips({ nombre: "meds", etiqueta: "Medicamentos indicados", valores: datos.medicamentos,
    sugerencias: sugMed, ayuda: "Buscar medicamento",
    mostrar: (id) => (nombreMed[id] ? `${nombreMed[id]} (${id})` : id),
    restringido: true, crear: enlaceCatalogo("medicamentos"),
    nota: "Sin medicamentos, ante este diagnóstico el sistema refiere al médico." });

  const grupo = "enfermedad-" + ++secuencia;
  const formulario = el("form", { clase: "admin-formulario", novalidate: true },
    pliegue(grupo, "Enfermedad y síntomas", el("div", { clase: "admin-formulario" },
      campoId, campoNombre, cardinales, relacionadas), true),
    pliegue(grupo, "Criterios y evolución", el("div", { clase: "admin-formulario" },
      criterio, campoMinimo, campoDiaMin, campoDiaMax)),
    pliegue(grupo, "Factores de riesgo y exclusiones", el("div", { clase: "admin-formulario" }, factores, exclusiones)),
    pliegue(grupo, "Complicaciones y medicamentos", el("div", { clase: "admin-formulario" }, complicaciones, meds)),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, nueva ? "Crear enfermedad" : "Guardar cambios"),
      !nueva && el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: eliminar }, "Eliminar")));

  formulario.datos = () => {
    const enfermedad = formulario.elements.enfermedad.value.trim();
    if (!ID_VALIDO.test(enfermedad)) throw new Error("El identificador debe ir en minúsculas, sin tildes ni espacios (letras, números y guion bajo).");
    return {
      enfermedad,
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
  };
  return formulario;
}
