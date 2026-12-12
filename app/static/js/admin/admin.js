/* Módulo administrativo: utilidades comunes. Todo el contenido dinámico se
   inserta con textContent para no interpretar datos como HTML. */

function el(etiqueta, atributos, ...hijos) {
  const nodo = document.createElement(etiqueta);
  for (const [clave, valor] of Object.entries(atributos || {})) {
    if (valor === null || valor === undefined || valor === false) continue;
    if (clave === "clase") nodo.className = valor;
    else if (clave.startsWith("on")) nodo.addEventListener(clave.slice(2), valor);
    else nodo.setAttribute(clave, valor === true ? "" : valor);
  }
  for (const hijo of hijos.flat()) {
    if (hijo === null || hijo === undefined || hijo === false) continue;
    nodo.append(hijo.nodeType ? hijo : document.createTextNode(String(hijo)));
  }
  return nodo;
}

async function api(ruta, metodo = "GET", cuerpo) {
  const opciones = { method: metodo, credentials: "same-origin", headers: {} };
  if (cuerpo !== undefined) {
    opciones.headers["Content-Type"] = "application/json";
    opciones.body = JSON.stringify(cuerpo);
  }
  const respuesta = await fetch(ruta, opciones);
  if (respuesta.status === 401) {  // la sesión venció: volver a iniciar sesión
    location.href = "/admin/login?next=" + encodeURIComponent(location.pathname);
    throw new Error("La sesión venció. Inicia sesión de nuevo.");
  }
  let datos = null;
  try { datos = await respuesta.json(); } catch (e) { /* sin cuerpo JSON */ }
  if (!respuesta.ok || !datos || !datos.ok) {
    throw new Error((datos && datos.error) || `Error ${respuesta.status}`);
  }
  return datos.data;
}

let temporizadorAviso = null;
function aviso(mensaje, tipo = "ok") {
  const caja = document.getElementById("aviso");
  if (!caja) return;
  caja.textContent = mensaje;
  caja.className = `aviso-admin aviso-${tipo}`;
  caja.setAttribute("role", tipo === "error" ? "alert" : "status");
  caja.title = "Clic para cerrar";
  caja.onclick = () => { caja.hidden = true; };
  caja.hidden = false;
  clearTimeout(temporizadorAviso);
  temporizadorAviso = setTimeout(() => { caja.hidden = true; }, tipo === "ok" ? 4000 : 9000);
}

async function intentar(accion) {
  try { return await accion(); }
  catch (e) { aviso(e.message, "error"); return undefined; }
}

function csv(texto) {
  return String(texto || "").split(",").map((t) => t.trim()).filter(Boolean);
}

function numeroONulo(valor) {
  return valor === "" || valor === null || valor === undefined ? null : Number(valor);
}

/* Campo de formulario a partir de su descripción. */
function campo(def, valor) {
  let control;
  if (def.tipo === "select") {
    control = el("select", { name: def.nombre, id: `c-${def.nombre}` },
      (def.opcional ? [el("option", { value: "" }, "—")] : []),
      def.opciones.map((o) => {
        const [v, t] = Array.isArray(o) ? o : [o, o];
        return el("option", { value: v, selected: String(valor ?? "") === String(v) }, t);
      }));
  } else if (def.tipo === "area") {
    control = el("textarea", { name: def.nombre, id: `c-${def.nombre}`, rows: 2 });
    control.value = valor ?? "";
  } else {
    control = el("input", {
      name: def.nombre, id: `c-${def.nombre}`, type: def.tipo || "text",
      step: def.tipo === "number" ? (def.paso || "1") : null,
      min: def.min, max: def.max, placeholder: def.ayuda || null,
      readonly: def.soloLectura,
    });
    control.value = valor ?? "";
  }
  return el("label", { clase: "campo", for: `c-${def.nombre}` },
    el("span", {}, def.etiqueta), control);
}

function leerFormulario(formulario, defs) {
  const datos = {};
  for (const def of defs) {
    const valor = formulario.elements[def.nombre].value;
    if (def.tipo === "number") datos[def.nombre] = numeroONulo(valor);
    else if (def.csv) datos[def.nombre] = csv(valor);
    else datos[def.nombre] = valor === "" && def.opcional ? null : valor;
  }
  return datos;
}

/* --- Sugerencias de ids y avisos ------------------------------------------ */

/* Texto de ayuda según el id escrito: reutilizar un id conocido es lo que hace
   que el dato influya en el diagnóstico. */
function pistaDeId(valor, conocidos) {
  const id = String(valor || "").trim();
  if (!id) return null;
  const hallado = conocidos.find((c) => c.id === id);
  if (hallado && hallado.usada_por.length) {
    return ["ok", `Ya existe. Influye en el diagnóstico de: ${hallado.usada_por.join(", ")}.`];
  }
  if (hallado) {
    return ["aviso", `Ya existe en otros casos, pero ninguna enfermedad lo usa: no influye en el diagnóstico.`];
  }
  return ["aviso", `Id nuevo: se mostrará en el caso, pero no influirá en el diagnóstico hasta que una enfermedad lo use (pestaña Enfermedades).`];
}

/* Campo de texto con lista de sugerencias (datalist) y, opcionalmente, pista. */
function campoConSugerencias(def, valor, sugerencias, pistaEtiqueta) {
  const etiqueta = campo({ ...def, tipo: "text" }, valor);
  const control = etiqueta.querySelector("input");
  const idLista = `dl-${def.nombre}`;
  control.setAttribute("list", idLista);
  control.setAttribute("autocomplete", "off");
  etiqueta.append(el("datalist", { id: idLista },
    sugerencias.map((s) => el("option", { value: s.id }, s.nombre || ""))));
  if (pistaEtiqueta) {
    const pista = el("small", { clase: "pista", "aria-live": "polite" });
    const actualizar = () => {
      const r = pistaDeId(control.value, sugerencias);
      pista.textContent = r ? r[1] : "";
      pista.className = "pista" + (r ? ` pista-${r[0]}` : "");
    };
    control.addEventListener("input", actualizar);
    etiqueta.append(pista);
    actualizar();
  }
  return etiqueta;
}

/* Lista desplegable agrupada (optgroup) para elegir un elemento existente.
   grupos: [{titulo, items: [{id, nombre}]}]. etiqueta.llenar(grupos, actual) la recalcula. */
function campoSelectAgrupado(def, valor, grupos) {
  const sel = el("select", { name: def.nombre, id: `c-${def.nombre}` });
  const etiqueta = el("label", { clase: "campo", for: `c-${def.nombre}` }, el("span", {}, def.etiqueta), sel);
  etiqueta.llenar = (gs, actual) => {
    const conItems = gs.filter((g) => g.items.length);
    sel.replaceChildren(
      el("option", { value: "" }, conItems.length ? "Elegir…" : "El caso aún no tiene evidencias ni antecedentes"),
      ...conItems.map((g) => el("optgroup", { label: g.titulo },
        ...g.items.map((i) => el("option", { value: i.id, selected: i.id === actual },
          i.nombre && i.nombre !== i.id ? `${i.nombre} · ${i.id}` : i.id)))));
  };
  etiqueta.llenar(grupos, valor);
  return etiqueta;
}

/* Lista desplegable de elementos ya existentes para rellenar un formulario.
   cfg: titulo, etiqueta, lista [{id, nombre, tipo?}], usados() -> Set de ids que
   no deben ofrecerse, alElegir(item). nodo.refrescar() vuelve a calcular las opciones. */
function selectorExistentes(cfg) {
  const sel = el("select", { clase: "chips-existentes", "aria-label": cfg.titulo });
  function refrescar() {
    const usados = cfg.usados();
    const libres = cfg.lista.filter((x) => !usados.has(x.id));
    sel.replaceChildren(
      el("option", { value: "" }, libres.length ? cfg.etiqueta : "No quedan más por elegir"),
      ...libres.map((x) => el("option", { value: x.id }, x.nombre && x.nombre !== x.id ? `${x.nombre} · ${x.id}` : x.id)));
    sel.disabled = !libres.length;
  }
  sel.addEventListener("change", () => {
    const x = cfg.lista.find((i) => i.id === sel.value);
    if (x) cfg.alElegir(x);
    sel.value = "";
  });
  refrescar();
  const nodo = el("label", { clase: "campo campo-ancho" }, el("span", {}, cfg.titulo), sel);
  nodo.refrescar = refrescar;
  return nodo;
}

/* Rellena identificador, texto y tipo de un formulario con un elemento existente. */
function rellenarDesdeExistente(formulario, campoId, x) {
  const ident = formulario.elements[campoId];
  ident.value = x.id;
  ident.dispatchEvent(new Event("input"));
  if (formulario.elements.texto) formulario.elements.texto.value = x.nombre || "";
  if (x.tipo && formulario.elements.tipo
      && [...formulario.elements.tipo.options].some((o) => o.value === x.tipo)) {
    formulario.elements.tipo.value = x.tipo;
  }
}

/* Entrada de varios valores como "chips". nodo.valor() devuelve la lista actual,
   incluido lo que haya quedado escrito sin confirmar. */
function entradaDeChips(cfg) {
  const items = [...(cfg.valores || [])];
  const clave = cfg.clave || ((x) => x);
  const mostrar = cfg.mostrar || ((x) => x);
  const lista = el("div", { clase: "chips-lista" });
  const entrada = el("input", { type: "text", placeholder: cfg.ayuda || "", autocomplete: "off",
    list: cfg.sugerencias ? `dl-${cfg.nombre}` : null });
  const dl = cfg.sugerencias
    ? el("datalist", { id: `dl-${cfg.nombre}` }, cfg.sugerencias.map((s) => el("option", { value: s.id }, s.nombre || "")))
    : null;
  function pintar() {
    lista.replaceChildren(...(items.length ? items.map((item, i) =>
      el("span", { clase: "chip-edit" }, mostrar(item),
        el("button", { type: "button", "aria-label": `Quitar ${mostrar(item)}`,
          onclick: () => { items.splice(i, 1); pintar(); } }, "×")))
      : [el("span", { clase: "cuerpo-vacio" }, "Ninguno")]));
    pintarExistentes();
  }
  // Selector opcional de una opción excluyente (p. ej. presente / ausente).
  let seleccion = cfg.selector ? cfg.selector.defecto : null;
  const botonesSel = cfg.selector ? cfg.selector.opciones.map(([valor, texto]) =>
    el("button", { type: "button", clase: "selector-opcion" + (valor === seleccion ? " activa" : ""),
      "aria-pressed": valor === seleccion ? "true" : "false",
      onclick: () => {
        seleccion = valor;
        botonesSel.forEach((b) => {
          const activo = b.dataset.valor === valor;
          b.classList.toggle("activa", activo);
          b.setAttribute("aria-pressed", activo ? "true" : "false");
        });
      } }, texto)) : [];
  botonesSel.forEach((b, i) => { b.dataset.valor = cfg.selector.opciones[i][0]; });
  const selector = cfg.selector
    ? el("div", { clase: "selector-grupo", role: "group", "aria-label": cfg.selector.etiqueta || "Opción" }, botonesSel)
    : null;
  // Lista desplegable de elementos ya existentes: al elegir uno se agrega al instante
  // y deja de ofrecerse mientras esté elegido (vuelve a aparecer al quitarlo).
  const existentes = cfg.existentes
    ? el("select", { clase: "chips-existentes", "aria-label": cfg.existentes.etiqueta || "Elegir existente" })
    : null;
  function pintarExistentes() {
    if (!existentes) return;
    const elegidos = new Set(items.map(clave));
    const libres = cfg.existentes.lista.filter((x) => !elegidos.has(clave(cfg.existentes.aItem(x))));
    existentes.replaceChildren(
      el("option", { value: "" }, libres.length ? (cfg.existentes.etiqueta || "Elegir existente…") : "No quedan más por elegir"),
      ...libres.map((x) => el("option", { value: String(cfg.existentes.lista.indexOf(x)) },
        x.nombre + (x.usada_por && x.usada_por.length ? ` — ${x.usada_por.join(", ")}` : ""))));
    existentes.disabled = !libres.length;
  }
  if (existentes) {
    existentes.addEventListener("change", () => {
      if (existentes.value === "") return;
      const item = cfg.existentes.aItem(cfg.existentes.lista[Number(existentes.value)]);
      if (!items.some((x) => clave(x) === clave(item))) items.push(item);
      pintar();
    });
  }
  function agregar() {
    const crudo = entrada.value.trim();
    if (!crudo) return true;
    let item;
    try { item = cfg.parse ? cfg.parse(crudo, seleccion) : crudo; }
    catch (e) { aviso(e.message, "error"); return false; }
    if (!items.some((x) => clave(x) === clave(item))) items.push(item);
    entrada.value = "";
    pintar();
    return true;
  }
  entrada.addEventListener("keydown", (ev) => {
    if (ev.key === "Enter" || ev.key === ",") { ev.preventDefault(); agregar(); }
  });
  const nodo = el("div", { clase: "campo chips-campo" },
    el("span", {}, cfg.etiqueta),
    lista,
    existentes && el("div", { clase: "chips-entrada" }, existentes),
    el("div", { clase: "chips-entrada" }, entrada, selector,
      el("button", { clase: "boton-admin", type: "button", onclick: agregar }, "Agregar")),
    cfg.nota && el("small", { clase: "pista" }, cfg.nota),
    dl);
  nodo.valor = () => { if (!agregar()) throw new Error(`Revisa «${cfg.etiqueta}».`); return items; };
  pintar();
  return nodo;
}

const menuAdmin = document.querySelector(".abrir-menu");
menuAdmin?.addEventListener("click", () => {
  const abierto = menuAdmin.getAttribute("aria-expanded") === "true";
  menuAdmin.setAttribute("aria-expanded", String(!abierto));
});
