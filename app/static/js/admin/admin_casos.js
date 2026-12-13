const DEF_PACIENTE = [
  { nombre: "nombre", etiqueta: "Nombre" },
  { nombre: "edad", etiqueta: "Edad (años)", tipo: "number", min: 0 },
  { nombre: "peso_kg", etiqueta: "Peso (kg)", tipo: "number", paso: "0.1", min: 1 },
  { nombre: "sexo", etiqueta: "Sexo", tipo: "select", opciones: [["f", "Femenino"], ["m", "Masculino"]] },
  { nombre: "embarazo", etiqueta: "Embarazo", tipo: "select", opciones: OP.embarazos },
  { nombre: "alergias", etiqueta: "Alergias", csv: true, ayuda: "aine, penicilinas" },
  { nombre: "enfermedades_cronicas", grupo: "condiciones", etiqueta: "Enfermedades crónicas", csv: true, ayuda: "asma, hipertension" },
  { nombre: "tratamientos_actuales", grupo: "sustancias", etiqueta: "Tratamiento actual", csv: true, ayuda: "enalapril" },
];

const editor = document.getElementById("editor");
const filtro = document.getElementById("filtro");
let casos = [], activo, revision = 0;
function listar() {
  const texto = normalizarBusqueda(filtro.value);
  document.getElementById("lista-casos").replaceChildren(...casos
    .filter(c => normalizarBusqueda(c.titulo + " " + c.caso_id).includes(texto))
    .map(c => el("li", {}, el("button", {
      clase: "boton-admin" + (activo === c.caso_id ? " activo" : ""), type: "button",
      onclick: () => intentar(() => abrir(c.caso_id)),
    }, c.titulo, el("span", { clase: c.faltantes.length ? "faltantes" : "completo", title: c.faltantes.join(", ") },
      c.faltantes.length ? "Pendiente · " + c.faltantes.length + " requisitos" : "Cumple los mínimos")))));
}
filtro.oninput = listar;
document.getElementById("nuevo").onclick = () => nuevoCaso(async c => {
  filtro.value = "";
  await cargar(c.caso_id);
});

async function cargar(id) {
  casos = await api("/api/admin/casos");
  await abrir(id || casos[0]?.caso_id);
}

async function abrir(id, solo = null) {
  const turno = ++revision;
  if (!id) {
    listar();
    editor.replaceChildren(el("p", { clase: "panel" }, "Crea un caso para empezar."));
    return;
  }
  const base = rutaCaso(id);
  const [caso, conocidos, enfermedades, lista] = await Promise.all([
    api(base), api("/api/admin/ids-conocidos"), api("/api/admin/enfermedades"),
    solo && api("/api/admin/casos"),
  ]);
  if (turno !== revision) return;
  if (lista) casos = lista;
  activo = id;
  listar();
  const actualizar = clave => abrir(id, clave);
  const paneles = [
    ["datos", "Datos del caso", caso.caso_id, () => datosCaso(caso, actualizar)],
    ["paciente", "Paciente", caso.paciente?.nombre || "Pendiente", () => paciente(caso, conocidos, actualizar)],
    ["candidatas", "Enfermedades candidatas", 4, () => candidatas(caso, enfermedades, actualizar)],
    ["evidencias", "Síntomas, signos y pruebas", 10, () => registros(caso, "evidencias", actualizar)],
    ["antecedentes", "Antecedentes", 5, () => registros(caso, "antecedentes", actualizar)],
    ["declaraciones", "Declaraciones", 5, () => registros(caso, "declaraciones", actualizar)],
  ];
  if (!solo) editor.replaceChildren();
  paneles.forEach(([clave, titulo, meta, dibujar], i) => {
    const minimo = typeof meta === "number";
    const declaraciones = clave === "declaraciones";
    const cantidad = declaraciones ? caso.declaraciones.filter(d => d.emisor === "paciente").length : caso[clave]?.length;
    const estado = minimo ? cantidad + " / " + meta + (declaraciones ? " del paciente" : " mín.") : meta;
    const resumen = [el("b", {}, "0" + (i + 1)), el("span", {}, titulo),
      el("small", { clase: minimo && cantidad < meta ? "pendiente" : "" }, estado)];
    const anterior = editor.children[i];
    // Mantener los borradores de otras secciones al guardar una de ellas.
    if (anterior && solo !== clave && ["datos", "paciente"].includes(clave)) return;
    const panel = pliegue("expediente", resumen, dibujar(), anterior ? anterior.open : i === 0);
    if (anterior) anterior.replaceWith(panel);
    else editor.append(panel);
  });
}

function datosCaso(caso, actualizar) {
  const f = el("form", { clase: "admin-formulario datos-caso" }, DEF_CASO.map(d => campo(d, caso[d.nombre])),
    el("div", { clase: "admin-botones" },
      el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Guardar datos del caso"),
      el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => intentar(async () => {
        if (!confirm("¿Eliminar «" + caso.titulo + "» con todos sus datos? No se puede deshacer.")) return;
        await api(rutaCaso(caso.caso_id), "DELETE");
        await cargar();
        aviso("Caso eliminado.");
      }) }, "Eliminar caso")));
  selectorPortada(f, caso);
  alGuardar(f, async () => {
    await api(rutaCaso(caso.caso_id), "PUT", { ...leerFormulario(f, DEF_CASO), portada: f.elements.portada.value });
    if (activo === caso.caso_id) await actualizar("datos");
    aviso("Datos del caso guardados.");
  });
  return f;
}

function paciente(caso, conocidos, actualizar) {
  const p = caso.paciente || {};
  const f = el("form", { clase: "admin-formulario" }, DEF_PACIENTE.map(d => campoClinico(d, p[d.nombre], conocidos)),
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
  alGuardar(f, async () => {
    await api(rutaCaso(caso.caso_id) + "/paciente", "PUT", leerFormulario(f, DEF_PACIENTE));
    if (activo === caso.caso_id) await actualizar("paciente");
    aviso("Paciente guardado.");
  });
  return f;
}

function candidatas(caso, enfermedades, actualizar) {
  const ruta = rutaCaso(caso.caso_id) + "/candidatas";
  const usadas = new Set(caso.candidatas.map(c => c.enfermedad));
  const opciones = enfermedades.filter(e => !usadas.has(e.enfermedad)).map(e => ({ id: e.enfermedad, nombre: e.nombre }));
  const nueva = enlaceCatalogo("enfermedades");
  const f = el("form", { clase: "admin-formulario" },
    referencia("Agregar enfermedad candidata", () => opciones, null, null, elegir => [
      { nombre: "＋ " + nueva.titulo, accion: () => nueva.abrir(item => { opciones.push(item); elegir(item); }) },
    ], "enfermedad"),
    el("button", { clase: "boton-admin boton-primario", type: "submit" }, "Agregar"));
  alGuardar(f, async () => {
    const enfermedad = f.elements.enfermedad.valor();
    if (!enfermedad) throw new Error("Elige una enfermedad del catálogo.");
    await api(ruta, "POST", { enfermedad });
    await actualizar("candidatas");
    aviso("Candidata agregada.");
  });
  return el("div", {}, f, el("div", { clase: "tabla-scroll" },
    el("table", { clase: "admin-tabla" }, el("tbody", {}, caso.candidatas.map(c =>
      el("tr", {}, el("td", {}, c.nombre), el("td", {}, el("code", {}, c.enfermedad)),
        el("td", {}, el("button", { clase: "boton-admin boton-peligro", type: "button", onclick: () => intentar(async () => {
          await api(ruta + "/" + c.enfermedad, "DELETE");
          await actualizar("candidatas");
          aviso("Candidata eliminada.");
        }) }, "Quitar"))))))));
}

function registros(caso, clave, actualizar) {
  const tipos = TIPOS_REGISTRO.filter(t => t.seccion === clave);
  const filas = caso[clave];
  const tipoFila = fila => tipos.find(t => !t.filtro || t.filtro(fila));
  const editar = (tipo, fila) => intentar(() => fichaRegistro(tipo, [{ ...caso, filas }], caso.caso_id,
    fila, () => actualizar(clave), true));
  const eliminar = fila => intentar(async () => {
    const id = fila[tipoFila(fila).id];
    if (!confirm("¿Eliminar «" + id + "»?")) return;
    await api(rutaCaso(caso.caso_id) + "/" + clave + "/" + id, "DELETE");
    await actualizar(clave);
    aviso("Registro eliminado.");
  });
  return el("div", {},
    el("div", { clase: "altas" }, tipos.map(t => el("button", {
      clase: "boton-admin boton-primario", type: "button", onclick: () => editar(t),
    }, altaRegistro(t)))),
    tablaRegistros(tipos[0].columnas, filas, fila => editar(tipoFila(fila), fila), eliminar));
}

intentar(() => cargar());
