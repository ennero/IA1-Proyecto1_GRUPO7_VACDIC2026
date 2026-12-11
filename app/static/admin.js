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
