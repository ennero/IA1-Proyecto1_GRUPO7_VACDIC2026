# Manual de usuario de Logic Detective

Logic Detective permite practicar con casos ficticios. Elige un caso, reúne evidencia y compara tu diagnóstico con el razonamiento del sistema.

## 1. Abrir un caso

En el inicio, revisa el motivo y la dificultad de cada caso. Selecciona **Abrir expediente** o usa **Caso aleatorio** para dejar que el sistema elija. Si el caso ya se había abierto, **Continuar consulta** vuelve al expediente existente. Si ya emitiste tu diagnóstico, selecciona **Revisar caso**.

![Inicio con el botón de caso aleatorio y las tres tarjetas de casos](capturas/01-inicio.webp)

## 2. Investigar

En **Investigar**, empieza por **Datos del paciente**. Luego puedes revisar las **Candidatas**, interrogar al paciente o a un familiar, consultar **Antecedentes**, abrir el **Examen** y comparar la **Línea temporal**.

En **Examen**, cada fila muestra un síntoma o signo a la izquierda y su estado a la derecha.

![Examen con estados en una columna fija](capturas/11-examen.webp)

En **Pruebas**, pulsa **Solicitar** junto a una prueba disponible. El resultado aparece en esa ventana. Usa el botón de cierre o la tecla **Esc** para dejar el hallazgo en el tablero y continuar. La marca ✓ indica qué acciones has consultado. El contador muestra cuántas cartas hay en el tablero.

El tablero muestra hasta tres notas por fila. Las amarillas corresponden a **Investigar**, las anaranjadas a **Analizar** y las verdes a **Concluir**. Selecciona **Ver detalle** para consultar una carta sin moverla. Al volver al caso, el tablero recupera el orden en que descubriste las pistas, las pruebas solicitadas y tu diagnóstico. Si el administrador actualiza los datos, las cartas reflejan la información actual. El tablero es compartido por caso en esta instalación.

![Tablero recuperado al volver al expediente](capturas/09-tablero.webp)

![Ventana de pruebas con un resultado solicitado y el tablero detrás](capturas/02-investigar.webp)

## 3. Analizar la evidencia

En **Analizar**, abre **Probabilidades** para ver cómo quedan ordenadas las candidatas. Contrasta ese orden con **Criterios mínimos**, **Exclusiones** y **Contradicciones**. Si necesitas orientación, usa **Pista del sistema**. **Tratamiento** y **Explicación lógica** muestran las conclusiones de la simulación y las reglas utilizadas.

![Vista de probabilidades con niveles y puntajes de las candidatas](capturas/03-analizar.webp)

## 4. Emitir el diagnóstico

Abre **Concluir → Emitir diagnóstico** y pulsa **Elegir** en la candidata que quieras registrar. La comparación aparece en la misma ventana con tu diagnóstico, el del sistema y el enlace **Abrir informe final**. En esta etapa también puedes consultar la **Bitácora**.

![Veredicto de la consulta con el enlace al informe final](capturas/04-concluir.webp)

## 5. Consultar o guardar el informe

Selecciona **Abrir informe final**. El informe reúne los datos del paciente ficticio, los diagnósticos, el tratamiento y la explicación. Para obtener una copia, pulsa **Imprimir / Guardar PDF** y elige **Guardar como PDF** en el cuadro de impresión del navegador.

![Informe final con el botón Imprimir o Guardar PDF](capturas/05-informe.webp)

## 6. Retomar una consulta

Abre **Mis consultas** desde la barra superior. Cada postal muestra el motivo de consulta, la dificultad y el estado del expediente. Pulsa cualquier parte de la postal para volver al tablero. El estado **Completada** indica que ya registraste un diagnóstico. Puedes volver a **Concluir** para abrir el informe o la bitácora.

![Mis consultas con un caso marcado como completado](capturas/06-mis-consultas.webp)

Si un botón falla o una prueba no aparece, consulta la [guía de solución de problemas](../solucion-de-problemas.md).

## Administración

Abre **Administración** e inicia sesión. El menú de la izquierda agrupa las herramientas. En móvil, toca **Secciones de administración** para desplegarlo. En **Panel de control** puedes revisar los totales y en **Base de conocimiento** buscar registros. Los formularios de edición permiten modificar los datos de la simulación. Cierra la sesión cuando termines.

![Panel de administración](capturas/08-admin.webp)

### Editar un expediente

En **Casos clínicos**, elige un caso en la lista o búscalo por título. La primera sección se abre automáticamente. Pulsa un encabezado para abrir ese apartado y plegar el anterior. Puedes alternar entre secciones mientras escribes. Guarda los cambios de cada formulario antes de cambiar de caso o salir.

![Seis apartados del caso y sus requisitos](capturas/13-expediente.webp)

Para agregar síntomas, pruebas, antecedentes o declaraciones, pulsa el botón de alta en el encabezado de la sección. Si filtraste por caso, ese expediente ya estará seleccionado. **Editar** abre el registro en una ventana. Usa **Cancelar** para volver a la lista.

Los campos con sugerencias permiten buscar por texto o identificador. Selecciona una opción con el ratón o con las flechas y **Enter**. Si el campo admite altas, puedes crear un registro desde el mismo menú. Cada alta que confirmes se guarda aunque después canceles el formulario principal.

### Elegir una portada

En **Casos clínicos**, pulsa **Nuevo caso** y escribe el título. Por ejemplo, «Dolor de oído» sugiere un retrato relacionado. La sugerencia admite tildes, plurales y algunos errores de escritura, como «Feibre». Si falta una coincidencia disponible se asigna una escena genérica libre. Con **Elegir portada** puedes escoger entre las ilustraciones disponibles de un catálogo de 50. Las portadas que usan otros casos quedan reservadas hasta que se cambien o se elimine el caso. Si cambias el título, tu elección manual se conserva. Para volver a la sugerencia automática pulsa **Sugerir por título**. Confirma con **Crear caso** o **Guardar datos del caso**.

![Galería de portadas](capturas/10-portadas.webp)

### Consultar medicamentos

En el menú lateral selecciona **Medicamentos**. Busca por nombre, principio activo o familia y elige un registro de la lista para ver sus datos.

![Catálogo de medicamentos y menú lateral](capturas/12-medicamentos.webp)
