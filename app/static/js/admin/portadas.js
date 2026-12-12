// Las coincidencias del título solo sugieren una ilustración. La elección manual prevalece.
function sugerirPortada(titulo, catalogo) {
  const palabras = titulo.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").split(/[^a-z]+/);
  return catalogo.find(p => p.claves && p.claves.split(" ").some(clave =>
    palabras.includes(clave) || palabras.includes(clave + "s"))) || catalogo.find(p => p.id === "20");
}

function selectorPortada(form, caso) {
  const catalogo = [...OP.portadas];
  if (caso && Object.hasOwn(OP.originales, caso.caso_id)) {
    catalogo.unshift({ id: caso.caso_id, titulo: "Retrato original", src: OP.originales[caso.caso_id] });
  }
  const titulo = form.elements.titulo;
  const valor = el("input", { type: "hidden", name: "portada" });
  const imagen = el("img", { alt: "" });
  const nombre = el("span", {});
  const abrir = el("button", { type: "button", clase: "boton-admin", "aria-haspopup": "dialog" }, "Elegir portada");
  const automatico = el("button", { type: "button", clase: "boton-admin" }, "Sugerir por título");
  const opciones = el("div", { clase: "galeria" });
  const cerrar = el("button", { type: "button", clase: "boton-admin" }, "Cerrar");
  const dialogo = el("dialog", { clase: "album", "aria-label": "Ilustraciones del caso" },
    el("header", {}, el("h3", {}, "Portada del expediente"), cerrar), opciones);
  const selector = el("div", { clase: "portada-editor" }, valor, imagen,
    el("div", {}, nombre, abrir, automatico), dialogo);
  form.querySelector(".admin-botones").before(selector);

  let manual = Boolean(caso);
  function elegir(p) {
    valor.value = p.id;
    nombre.textContent = (manual ? "Portada · " : "Sugerencia · ") + p.titulo;
    imagen.src = p.src;
    for (const boton of opciones.children) boton.setAttribute("aria-pressed", boton.dataset.id === p.id);
  }
  function sugerir() {
    manual = false;
    elegir(sugerirPortada(titulo.value, catalogo));
  }
  for (const p of catalogo) {
    const boton = el("button", { type: "button", "data-id": p.id },
      el("img", { alt: "", src: p.src }), p.titulo);
    boton.onclick = () => {
      manual = true;
      elegir(p);
      dialogo.close();
    };
    opciones.append(boton);
  }
  titulo.addEventListener("input", () => { if (!manual) sugerir(); });
  automatico.onclick = sugerir;
  abrir.onclick = () => {
    dialogo.showModal();
    opciones.querySelector('[aria-pressed="true"]').focus();
  };
  cerrar.onclick = () => dialogo.close();
  form.addEventListener("reset", () => queueMicrotask(sugerir));
  if (caso) elegir(catalogo.find(p => p.id === caso.portada));
  else sugerir();
}
