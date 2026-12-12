# Manual de usuario de Logic Detective

Logic Detective permite practicar con casos ficticios. Elige un caso, reúne evidencia y compara tu diagnóstico con el razonamiento del sistema.

## 1. Abrir un caso

En el inicio, revisa el motivo y la dificultad de cada caso. Selecciona **Abrir expediente** o usa **Caso aleatorio** para dejar que el sistema elija. Si el caso ya se había abierto, **Continuar consulta** vuelve al expediente existente. Si ya emitiste tu diagnóstico, selecciona **Revisar caso**.

![Inicio con el botón de caso aleatorio y las tres tarjetas de casos](capturas/01-inicio.webp)

## 2. Investigar

En **Investigar**, empieza por **Datos del paciente**. Luego puedes revisar las **Candidatas**, interrogar al paciente o a un familiar, consultar **Antecedentes**, abrir el **Examen** y comparar la **Línea temporal**.

En **Pruebas**, pulsa **Solicitar** junto a una prueba disponible. El resultado aparece en esa ventana. Usa el botón de cierre o la tecla **Esc** para dejar el hallazgo en el tablero y continuar. La marca ✓ indica qué acciones has consultado. El contador muestra cuántas cartas hay en el tablero.

Selecciona **Ver detalle** para consultar una carta sin moverla. Al volver al caso, el tablero recupera el orden en que descubriste las pistas, las pruebas solicitadas y tu diagnóstico. Si el administrador actualiza los datos, las cartas reflejan la información actual. El tablero es compartido por caso en esta instalación.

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

Abre **Mis consultas** desde la barra superior. Selecciona un caso para volver a él. El estado **Completada** indica que ya registraste un diagnóstico. Puedes volver a **Concluir** para abrir el informe o la bitácora.

![Mis consultas con un caso marcado como completado](capturas/06-mis-consultas.webp)

Si un botón falla o una prueba no aparece, consulta la [guía de solución de problemas](../solucion-de-problemas.md).

## Administración

Si el módulo está habilitado, abre **Administración** e inicia sesión. En **Panel** puedes revisar los totales y en **Base de conocimiento** buscar registros. Las pestañas de edición permiten modificar los datos de la simulación. Cierra la sesión cuando termines.

![Panel de administración](capturas/08-admin.webp)

### Elegir una portada

En **Casos clínicos**, escribe el título del caso nuevo. Por ejemplo, «Dolor de oído» sugiere un retrato relacionado. Con **Elegir portada** puedes seleccionar una de las 20 ilustraciones. Si cambias el título, tu elección manual se conserva. Para volver a la sugerencia automática pulsa **Sugerir por título**. Confirma con **Crear caso** o **Guardar datos del caso**.

![Galería de portadas](capturas/10-portadas.webp)
