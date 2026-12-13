# Manual de usuario de Logic Detective

Logic Detective permite practicar con casos ficticios. Elige un caso, reúne evidencia y compara tu diagnóstico con el razonamiento del sistema.

**Aviso académico.** Sistema con fines exclusivamente académicos; no sustituye el criterio de un profesional de la salud y no debe usarse con pacientes reales. Todos los casos y pacientes son ficticios.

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

El informe se habilita al registrar tu elección. Si ninguna candidata vigente cumple los criterios mínimos o hay un empate en el primer lugar, verás **Sin diagnóstico concluyente**. Tu elección queda registrada sin calificación. Una referencia puede deberse a una alarma, a la falta de un diagnóstico concluyente o a que el catálogo no ofrece un tratamiento compatible. Las señales de alarma se muestran por separado.

![Vista de probabilidades con niveles y puntajes de las candidatas](capturas/03-analizar.webp)

## 4. Emitir el diagnóstico

Abre **Concluir → Emitir diagnóstico** y pulsa **Elegir** en la candidata que quieras registrar. La comparación aparece en la misma ventana con tu diagnóstico, el del sistema, las posibles complicaciones de la enfermedad y el enlace **Abrir informe final**. En esta etapa también puedes consultar la **Bitácora**.

![Veredicto de la consulta con el enlace al informe final](capturas/04-concluir.webp)

## 5. Consultar o guardar el informe

Selecciona **Abrir informe final**. El informe reúne los datos del paciente ficticio, los diagnósticos, las posibles complicaciones (cuando ya emitiste tu diagnóstico), el tratamiento y la explicación. Para obtener una copia, pulsa **Imprimir / Guardar PDF** y elige **Guardar como PDF** en el cuadro de impresión del navegador.

![Informe final con el botón Imprimir o Guardar PDF](capturas/05-informe.webp)

## 6. Retomar una consulta

Abre **Mis consultas** desde la barra superior. Cada postal muestra el motivo de consulta, la dificultad y el estado del expediente. Pulsa cualquier parte de la postal para volver al tablero. El estado **Completada** indica que ya registraste un diagnóstico. Puedes volver a **Concluir** para abrir el informe o la bitácora.

![Mis consultas con un caso marcado como completado](capturas/06-mis-consultas.webp)

En el teléfono el recorrido funciona igual: el tablero se apila en una sola columna de notas clavadas y, dentro de un caso, **↑ Volver a las acciones** vuelve a mostrar las etapas y sus botones. Usa **Mis consultas** de la barra superior para cambiar de expediente.

![Tablero de hallazgos visto en el teléfono](capturas/07-movil.webp)

Si un botón falla o una prueba no aparece, consulta la [guía de solución de problemas](../solucion-de-problemas.md).

## 7. Administración

El módulo de administración permite crear y modificar los casos, las enfermedades y los medicamentos de la simulación. Los cambios se aplican de inmediato en el motor de Prolog, sin reiniciar la aplicación, y se conservan aunque el servicio se reinicie.

- [Iniciar y cerrar sesión](#71-iniciar-y-cerrar-sesión)
- [Panel de control y bitácora](#72-panel-de-control-y-bitácora)
- [Casos clínicos](#73-casos-clínicos)
- [Síntomas, pruebas, antecedentes y declaraciones](#74-síntomas-pruebas-antecedentes-y-declaraciones)
- [Enfermedades](#75-enfermedades)
- [Medicamentos](#76-medicamentos)
- [Base de conocimiento](#77-base-de-conocimiento)
- [Mensajes frecuentes](#78-mensajes-frecuentes)

### 7.1. Iniciar y cerrar sesión

Selecciona **Administración** en la barra superior, escribe tu usuario y contraseña y pulsa **Iniciar sesión**. El equipo entrega las credenciales; en una instalación local con Docker Compose se usan las indicadas en la [guía de instalación](../../../README.md#módulo-administrativo).

![Formulario de inicio de sesión del módulo administrativo](capturas/14-login.webp)

- Tras 5 intentos fallidos, el acceso se bloquea por un máximo de 5 minutos. La pantalla indica cuántos segundos faltan.
- La sesión dura 8 horas. Cuando vence, la aplicación vuelve a pedir las credenciales.
- Para salir, pulsa **Cerrar sesión** al final del menú lateral.

El menú de la izquierda agrupa las herramientas en **Gestión**, **Investigación** y **Catálogos**. En móvil, toca **Secciones de administración** para desplegarlo.

### 7.2. Panel de control y bitácora

Es la primera pantalla al entrar. Se actualiza sola cada 30 segundos; con **Actualizar** puedes hacerlo en el momento.

![Panel de control con indicadores, requisitos por expediente y estado de las consultas](capturas/08-admin.webp)

| Apartado | Qué muestra |
| --- | --- |
| Alertas | Aparecen arriba solo si hay algo que revisar: casos incompletos, medicamentos sin indicación, enfermedades sin medicamento o fallos del sistema. **Revisar →** lleva a la pantalla correspondiente. |
| Indicadores | Totales de casos, medicamentos, enfermedades, reglas, consultas y acciones, y el cumplimiento medio de los casos. |
| Requisitos por expediente | Cuántas candidatas, evidencias, antecedentes y declaraciones tiene cada caso frente al mínimo, y si el paciente está registrado. |
| Estado de las consultas | Casos completados, iniciados y sin iniciar. |
| Medicamentos por familia | Cantidad de medicamentos en cada familia. |
| Cobertura de tratamiento | Cuántos medicamentos tiene indicados cada enfermedad. |
| Acciones más usadas | Las acciones que más se repiten en la bitácora de todas las consultas. |
| Actividad reciente | Las últimas entradas de la bitácora, con acción, caso y fecha. |
| Estado del sistema | Estado del motor Prolog, tipo de almacenamiento y fecha de la última edición. |

![Acciones más usadas, actividad reciente y estado del sistema](capturas/15-panel-actividad.webp)

El panel resume la bitácora de todas las consultas. Para ver la bitácora **completa de una consulta**, abre ese caso y selecciona **Concluir → Bitácora**. La bitácora es un registro automático: no se edita ni se borra desde Administración.

### 7.3. Casos clínicos

En **Casos clínicos** verás la lista de casos a la izquierda y el expediente del caso elegido a la derecha. Cada caso indica **Cumple los mínimos** o cuántos requisitos tiene pendientes. Usa **Buscar caso** para filtrar.

Los mínimos de un caso completo son: datos del paciente, 4 enfermedades candidatas, 10 evidencias (síntomas, signos y pruebas), 5 antecedentes y 5 declaraciones del paciente. Las declaraciones de familiares se registran aparte.

#### Crear un caso

1. Pulsa **Nuevo caso**.
2. Completa el **identificador** (por ejemplo `caso_oido`), el **título**, la **dificultad** (`basico`, `intermedio` o `avanzado`), los **días de evolución** y el **motivo de consulta**.
3. Revisa la portada sugerida y pulsa **Crear caso**.
4. Completa el resto del expediente en este orden: paciente, candidatas, evidencias, antecedentes y declaraciones.

![Ventana para crear un caso nuevo](capturas/16-nuevo-caso.webp)

Los identificadores empiezan con una letra minúscula y solo admiten minúsculas sin tildes ni ñ, números y guion bajo, hasta 60 caracteres. No se pueden cambiar después. Se admiten hasta 30 casos.

Completa los días de evolución: el motor los usa para comparar el caso con la evolución típica de cada enfermedad.

#### Elegir una portada

Al escribir el título se sugiere un retrato relacionado. La sugerencia admite tildes, plurales y algunos errores de escritura, como «Feibre»; si no hay una coincidencia disponible se asigna una escena genérica libre. Con **Elegir portada** puedes escoger entre las ilustraciones disponibles de un catálogo de 50. Las portadas que usan otros casos quedan reservadas hasta que se cambien o se elimine el caso. Si cambias el título, tu elección manual se conserva. Para volver a la sugerencia automática pulsa **Sugerir por título**.

![Galería de portadas](capturas/10-portadas.webp)

#### Editar un expediente

El expediente tiene seis apartados. Pulsa un encabezado para abrirlo y plegar el anterior. Guarda cada formulario antes de cambiar de caso o salir.

![Seis apartados del caso y sus requisitos](capturas/13-expediente.webp)

**01 · Datos del caso.** Modifica título, dificultad, días de evolución, motivo o portada y pulsa **Guardar datos del caso**.

**02 · Paciente.** Registra nombre, edad (0 a 120), peso en kg (1 a 400), sexo y embarazo. Si el sexo es masculino, el embarazo queda en `no_aplica`. En **Alergias**, **Enfermedades crónicas** y **Tratamiento actual** elige o escribe cada elemento y pulsa **Agregar**; la **×** lo quita. Termina con **Registrar paciente** o **Guardar paciente**. Estos datos determinan qué medicamentos se descartan. El paciente puede editarse, pero no eliminarse.

![Formulario de datos del paciente](capturas/17-paciente.webp)

**03 · Enfermedades candidatas.** Busca una enfermedad y pulsa **Agregar**. **Quitar** la retira del caso sin borrarla del catálogo. Si la enfermedad no existe, elige **＋ Nueva enfermedad** en el mismo buscador.

![Apartado de enfermedades candidatas](capturas/18-candidatas.webp)

**04, 05 y 06 · Evidencias, antecedentes y declaraciones.** Funcionan como se describe en la [sección 7.4](#74-síntomas-pruebas-antecedentes-y-declaraciones), con el caso ya seleccionado.

#### Eliminar un caso

Abre **Datos del caso**, pulsa **Eliminar caso** y confirma. Se borran el expediente y todos sus datos, sin posibilidad de deshacer. **Un caso que ya tiene una consulta registrada no se puede eliminar.**

### 7.4. Síntomas, pruebas, antecedentes y declaraciones

El grupo **Investigación** del menú muestra estos registros de todos los casos en una tabla. También puedes gestionarlos desde el expediente de cada caso.

- **Filtrar por caso** limita la tabla a un expediente.
- El botón de alta, arriba a la derecha, crea un registro. Elige primero el **caso**.
- **Editar** abre el registro en una ventana. El caso y el identificador no se pueden cambiar.
- **Eliminar** borra el registro tras confirmar.
- Las tablas muestran 50 registros por página. Cada caso admite hasta 60 evidencias, 60 antecedentes y 60 declaraciones.

En el campo **Identificador existente o nuevo** puedes reutilizar uno de la lista o escribir uno propio. Reutilizar un identificador que ya usa una enfermedad es lo que hace que el dato influya en el diagnóstico; el formulario indica dónde se usa. El texto visible pertenece al identificador: **si lo cambias, cambia en todos los casos que lo comparten**.

#### Síntomas y signos

Pulsa **Nuevo síntoma o signo** e indica identificador, **tipo** (`sintoma` o `signo`), **estado** (`presente` o `ausente`), **día de inicio** y **texto visible**. El día de inicio alimenta la línea temporal y no puede superar los días de evolución del caso.

![Tabla de síntomas y signos de todos los casos](capturas/19-sintomas.webp)

#### Pruebas

Pulsa **Nueva prueba** e indica identificador, estado, día de inicio, **nombre visible de la prueba** y **resultado que verá el usuario**. El resultado es obligatorio y admite hasta 400 caracteres.

![Ventana para agregar una prueba](capturas/20-nueva-prueba.webp)

#### Antecedentes

Pulsa **Nuevo antecedente** e indica identificador, **tipo** (`viaje`, `exposicion`, `alimento`, `contacto`, `cronico` u `otro`) y texto visible.

![Tabla de antecedentes](capturas/21-antecedentes.webp)

#### Declaraciones

Pulsa **Nueva declaración** e indica identificador, **emisor** (`paciente` o `familiar`), **sobre** qué evidencia o antecedente del caso habla, **valor** (`si` lo afirma, `no` lo niega) y lo que dice. Si la evidencia o el antecedente no existe todavía, puedes crearlo desde el mismo buscador.

El motor detecta una contradicción cuando dos declaraciones sobre el mismo tema tienen valores opuestos, o cuando una declaración no coincide con el estado de la evidencia.

![Ventana para agregar una declaración](capturas/22-nueva-declaracion.webp)

No se puede eliminar una evidencia o un antecedente citado por una declaración. Elimina primero la declaración.

### 7.5. Enfermedades

En **Enfermedades** están las reglas médicas que el motor usa para diagnosticar. Busca y selecciona una para editarla, o pulsa **Nueva enfermedad**. Se admiten hasta 60.

![Lista de enfermedades y formulario de edición](capturas/23-enfermedades.webp)

El formulario tiene cuatro apartados:

| Apartado | Campos |
| --- | --- |
| Enfermedad y síntomas | Identificador, nombre, **síntomas cardinales** (al menos uno) y otras evidencias relacionadas. |
| Criterios y evolución | Evidencias del **criterio mínimo**, cuántas deben coincidir, y los días mínimo y máximo de evolución típica (0 a 365). |
| Factores de riesgo y exclusiones | Antecedentes que favorecen la enfermedad y hallazgos que la descartan. En **Se descarta si…**, elige **Presente** o **Ausente** antes de seleccionar la evidencia. |
| Complicaciones y medicamentos | Complicaciones (elige una existente o escribe una nueva) y medicamentos indicados. |

![Ventana para crear una enfermedad](capturas/24-nueva-enfermedad.webp)

Pulsa **Crear enfermedad** o **Guardar cambios**. Las cardinales y las del criterio mínimo se agregan solas a las evidencias relacionadas.

Debajo del formulario pueden aparecer **advertencias**: evidencias o factores que ningún caso tiene, una enfermedad que no es candidata en ningún caso o sin medicamentos. No impiden guardar, pero explican por qué la enfermedad podría no activarse. Sin medicamentos indicados, el sistema refiere al médico.

Para quitar una enfermedad pulsa **Eliminar**. Si es candidata de algún caso, quítala primero de esos casos.

### 7.6. Medicamentos

Busca por nombre, principio activo o familia y selecciona un registro para verlo o editarlo. Se admiten hasta 200.

![Catálogo de medicamentos](capturas/12-medicamentos.webp)

Para crear uno, pulsa **Nuevo medicamento** y completa los tres apartados:

| Apartado | Campos |
| --- | --- |
| Datos del medicamento | Identificador, nombre comercial y presentación, principio activo y familia. Los cuatro son obligatorios. |
| Indicaciones y restricciones | Enfermedades para las que está indicado, contraindicaciones (enfermedades, condiciones crónicas o `embarazo`), interacciones con otras sustancias y edad mínima. |
| Dosis de referencia | Texto de la dosis y, de forma opcional, mg por kg y máximo diario. Estos dos valores se guardan solo si completas ambos; por ahora la consulta no calcula la dosis con ellos. |

![Ventana para crear un medicamento](capturas/25-nuevo-medicamento.webp)

Confirma con **Crear medicamento** o **Guardar cambios**. **Eliminar** lo retira del catálogo y de las indicaciones de las enfermedades, sin posibilidad de deshacer.

Las altas rápidas que abras desde otro formulario (una enfermedad o un medicamento nuevo) se guardan al confirmarlas, aunque después canceles el formulario principal.

### 7.7. Base de conocimiento

Es una vista de **solo lectura** de lo que Prolog tiene cargado. Tiene siete pestañas: casos clínicos, enfermedades, medicamentos, evidencias, antecedentes, síntomas de alarma y reglas de inferencia.

1. Elige una pestaña; el número indica cuántos elementos contiene.
2. Busca por nombre, identificador o dato.
3. Pulsa **Ver detalle** en una tarjeta.
4. Usa **Actualizar** para volver a leer los datos.

![Base de conocimiento en la pestaña de enfermedades](capturas/26-base-conocimiento.webp)

Los síntomas de alarma y las reglas de inferencia solo se consultan aquí: no se editan desde Administración.

### 7.8. Mensajes frecuentes

| Mensaje | Qué hacer |
| --- | --- |
| «Usuario o contraseña incorrectos.» | Revisa las credenciales con el equipo. |
| «Demasiados intentos fallidos…» | Espera el tiempo indicado. |
| «El módulo administrativo está deshabilitado…» | Falta configurar la instalación. Avisa a quien la administra. |
| «Selecciona un elemento de la lista.» | No basta con escribir: elige una opción del menú. |
| «El caso tiene una consulta registrada y no se puede eliminar.» | El caso se conserva. Puedes editarlo. |
| «La enfermedad es candidata de estos casos…» | Quítala de las candidatas de esos casos y vuelve a intentarlo. |
| «La evidencia la cita la declaración…» | Elimina primero la declaración. |
| «'dia' no puede superar los días de evolución del caso» | Corrige el día o aumenta los días de evolución. |
| «Otro caso ya utiliza esa portada.» | Elige otra ilustración. |

Cierra la sesión cuando termines.
