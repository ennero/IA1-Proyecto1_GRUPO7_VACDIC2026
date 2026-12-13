/* Un mismo buscador para referencias obligatorias e identificadores libres.
   El menú vive junto al campo y se dibuja en la capa superior del diálogo. */
function normalizarBusqueda(texto) {
  return texto.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replaceAll("_", " ").trim();
}

function buscador(entrada, opciones, elegir, extras = () => []) {
  const id = "opciones-" + ++secuencia;
  const lista = el("div", { clase: "opciones", role: "listbox", id, popover: "manual" });
  const nodo = el("div", { clase: "buscador" }, entrada, lista);
  entrada.setAttribute("role", "combobox");
  entrada.setAttribute("aria-controls", id);
  entrada.setAttribute("aria-autocomplete", "list");
  entrada.setAttribute("aria-expanded", "false");
  entrada.autocomplete = "off";
  let indice = -1, filas = [], eventos;

  function cerrar() {
    eventos?.abort();
    eventos = null;
    if (lista.matches(":popover-open")) lista.hidePopover();
    entrada.setAttribute("aria-expanded", "false");
    entrada.removeAttribute("aria-activedescendant");
    indice = -1;
  }
  function posicionar() {
    const r = entrada.getBoundingClientRect();
    const abajo = innerHeight - r.bottom;
    const arriba = abajo < 230 && r.top > abajo;
    Object.assign(lista.style, {
      width: Math.min(Math.max(r.width, 260), innerWidth - 24) + "px",
      left: Math.max(12, Math.min(r.left, innerWidth - Math.max(r.width, 260) - 12)) + "px",
      top: arriba ? "auto" : r.bottom + 3 + "px",
      bottom: arriba ? innerHeight - r.top + 3 + "px" : "auto",
      maxHeight: Math.min(265, Math.max(64, (arriba ? r.top : abajo) - 14)) + "px",
    });
  }
  function escoger(i) {
    const fila = filas[i];
    if (!fila) return;
    cerrar();
    if (fila.accion) intentar(fila.accion);
    else elegir(fila);
  }
  // Renderizar por lotes también al recorrer el catálogo con el teclado.
  function completarLista() {
    const inicio = lista.childElementCount;
    const lote = filas.slice(inicio, inicio + 50);
    lista.append(...lote.map((x, i) => el("div", {
      id: id + "-" + (inicio + i), role: "option", clase: x.accion ? "crear-opcion" : "",
      "aria-setsize": filas.length, "aria-posinset": inicio + i + 1,
      onclick: ev => { ev.preventDefault(); escoger(inicio + i); },
    }, x.nombre, x.id && x.nombre !== x.id && el("small", {}, x.id))));
  }
  lista.addEventListener("scroll", () => {
    if (lista.scrollTop + lista.clientHeight >= lista.scrollHeight - 80) completarLista();
  });
  function abrir(texto = "") {
    if (entrada.disabled || entrada.readOnly || !entrada.isConnected) return;
    const filtro = normalizarBusqueda(texto);
    const items = opciones().filter(x => !filtro || normalizarBusqueda(x.nombre + " " + x.id).includes(filtro));
    const acciones = extras(texto);
    filas = filtro ? [...items, ...acciones] : [...acciones, ...items];
    indice = -1;
    entrada.removeAttribute("aria-activedescendant");
    lista.replaceChildren();
    completarLista();
    if (!filas.length) lista.append(el("span", {}, "Sin coincidencias"));
    if (!eventos) {
      eventos = new AbortController();
      const { signal } = eventos;
      lista.showPopover();
      entrada.setAttribute("aria-expanded", "true");
      document.addEventListener("scroll", ev => {
        if (!lista.contains(ev.target)) cerrar();
      }, { capture: true, signal });
      window.addEventListener("resize", posicionar, { signal });
      entrada.closest("dialog")?.addEventListener("close", cerrar, { signal });
    }
    posicionar();
    lista.scrollTop = 0;
  }
  lista.addEventListener("mousedown", e => e.preventDefault());
  entrada.addEventListener("focus", () => entrada.select());
  entrada.addEventListener("click", () => { if (!eventos) abrir(); });
  entrada.addEventListener("input", () => abrir(entrada.value));
  entrada.addEventListener("blur", cerrar);
  entrada.addEventListener("keydown", e => {
    if (e.key === "Escape" && eventos) {
      e.preventDefault();
      cerrar();
    } else if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      e.preventDefault();
      if (!eventos) abrir();
      if (!filas.length) return;
      lista.children[indice]?.removeAttribute("aria-selected");
      indice = e.key === "ArrowDown" ? (indice + 1) % filas.length : (indice <= 0 ? filas.length : indice) - 1;
      while (lista.childElementCount <= indice) completarLista();
      const opcion = lista.children[indice];
      opcion.setAttribute("aria-selected", "true");
      entrada.setAttribute("aria-activedescendant", opcion.id);
      opcion.scrollIntoView({ block: "nearest" });
    } else if (e.key === "Enter" && eventos) {
      e.preventDefault();
      if (indice >= 0) escoger(indice);
      else if (filas.length && (!filas[0].accion || filas[0].directa)) escoger(0);
      else cerrar();
    } else if (e.key === "Enter" || e.key === ",") cerrar();
  });
  return nodo;
}

/* El valor enviado es el id. Escribir para buscar nunca envía un nombre como id. */
function referencia(etiqueta, opciones, actual, cambio, extras, nombre) {
  const entrada = el("input", { type: "text", placeholder: "Buscar o elegir…", "aria-label": etiqueta, name: nombre });
  let seleccionado;
  function fijar(id) {
    entrada.setCustomValidity("");
    seleccionado = opciones().find(x => x.id === id);
    entrada.value = seleccionado?.nombre || "";
  }
  function elegir(item) {
    fijar(item.id);
    cambio?.(item.id);
  }
  const nodo = el("div", { clase: "campo" }, el("span", {}, etiqueta),
    buscador(entrada, opciones, elegir, extras && (() => extras(elegir))));
  entrada.addEventListener("input", () => {
    entrada.setCustomValidity("Selecciona un elemento de la lista.");
  });
  entrada.addEventListener("keydown", ev => {
    if (ev.key === "Escape") fijar(seleccionado?.id);
  });
  entrada.addEventListener("blur", () => {
    if (entrada.validity.valid) return;
    const valor = normalizarBusqueda(entrada.value);
    const exactas = opciones().filter(x => [x.id, x.nombre].some(t => normalizarBusqueda(t) === valor));
    if (exactas.length === 1) elegir(exactas[0]);
  });
  entrada.valor = () => seleccionado?.id || "";
  entrada.fijar = fijar;
  fijar(actual);
  return nodo;
}

function identificador(def, valor, lista, elegido) {
  const etiqueta = campo(def, valor);
  const control = etiqueta.querySelector("input");
  if (control.readOnly) return etiqueta;
  const pista = el("small", { clase: "pista", "aria-live": "polite" });
  function actualizar() {
    const x = lista().find(i => i.id === control.value.trim());
    pista.textContent = x?.usada_por?.length ? "Se usa en " + x.usada_por.join(", ") :
      control.value && !x ? "Se agregará al guardar." : "";
  }
  function seleccionar(x) {
    control.value = x.id;
    actualizar();
    elegido?.(x);
  }
  control.addEventListener("input", actualizar);
  etiqueta.append(buscador(control, lista, seleccionar, t => t && !lista().some(i => i.id === t)
    ? [{ nombre: "＋ Usar nuevo identificador «" + t + "»", directa: true, accion: actualizar }] : []), pista);
  return etiqueta;
}

function entradaDeChips(cfg) {
  const items = [...(cfg.valores || [])];
  const clave = cfg.clave || (x => x);
  const mostrar = cfg.mostrar || (x => x);
  const lista = el("div", { clase: "chips-lista" });
  const entrada = el("input", { type: "text", placeholder: cfg.ayuda || "Buscar o escribir…",
    name: cfg.nombre, "aria-label": cfg.etiqueta });
  function pintar() {
    lista.replaceChildren(...items.map((item, i) =>
      el("span", { clase: "chip-edit" }, mostrar(item),
        el("button", { type: "button", "aria-label": "Quitar " + mostrar(item),
          onclick: () => { items.splice(i, 1); pintar(); } }, "×"))));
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
  const opciones = () => cfg.sugerencias || [];
  const convertir = t => cfg.parse ? cfg.parse(t, seleccion) : t;
  function agregar() {
    const valores = entrada.value.trim();
    if (!valores) return;
    const nuevos = (cfg.textoLibre ? [valores] : valores.split(",")).map(t => t.trim()).filter(Boolean).map(t => {
      const x = opciones().find(i => i.id === t || i.nombre.toLowerCase() === t.toLowerCase());
      if (cfg.restringido && !x) throw new Error("Elige una opción del catálogo en «" + cfg.etiqueta + "».");
      return convertir(x ? (cfg.textoLibre ? x.nombre : x.id) : t);
    });
    for (const item of nuevos) {
      if (!items.some(x => clave(x) === clave(item))) items.push(item);
    }
    entrada.value = "";
    pintar();
  }
  function elegir(x) {
    entrada.value = cfg.textoLibre ? x.nombre : x.id;
    agregar();
  }
  const libres = () => {
    const usados = new Set(items.map(clave));
    return opciones().filter(x => !usados.has(clave(convertir(cfg.textoLibre ? x.nombre : x.id))));
  };
  const menu = buscador(entrada, libres, elegir, texto => {
    if (cfg.crear) return [{ nombre: "＋ " + cfg.crear.titulo, accion: () => cfg.crear.abrir(x => {
      opciones().push(x);
      elegir(x);
    }) }];
    return texto && !opciones().some(i => i.id === texto)
      ? [{ nombre: "＋ Agregar «" + texto + "»", directa: true, accion: agregar }] : [];
  });
  entrada.addEventListener("keydown", ev => {
    if (ev.defaultPrevented || (ev.key !== "Enter" && (ev.key !== "," || cfg.textoLibre))) return;
    ev.preventDefault();
    intentar(agregar);
  });
  const nodo = el("div", { clase: "campo chips-campo" }, el("span", {}, cfg.etiqueta), lista,
    el("div", { clase: "chips-entrada" }, menu, selector,
      el("button", { clase: "boton-admin", type: "button", onclick: () => intentar(agregar) }, "Agregar")),
    cfg.nota && el("small", { clase: "pista" }, cfg.nota));
  entrada.valor = nodo.valor = () => { agregar(); return items; };
  pintar();
  return nodo;
}

function campoClinico(def, valor, conocidos) {
  if (!def.csv && !["principio_activo", "familia"].includes(def.nombre)) return campo(def, valor);
  const valores = conocidos[def.grupo || def.nombre] || [];
  const sugerencias = valores.map(id => ({ id, nombre: id.replaceAll("_", " ") }));
  if (!def.csv) return identificador(def, valor, () => sugerencias);
  return entradaDeChips({ ...def, valores: valor, sugerencias });
}
