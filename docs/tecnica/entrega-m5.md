# Prueba de humo de M5

La evidencia de la revisión final se registra en [#32](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/issues/32). Cada integrante anota la fecha, URL pública, versión, caso, resultado y capturas. Para ensayar, usa el [manual de usuario](../usuario/manual/README.md).

| Paso | Resultado esperado |
| --- | --- |
| Abrir la página inicial por HTTPS | Aparecen los tres casos y se carga el icono de la pestaña. |
| Iniciar un caso desde una tarjeta o con **Caso aleatorio** | Se abre una consulta. Volver a elegir ese caso recupera la consulta existente. |
| Investigar y solicitar una prueba | Aparece el resultado. Cerrar con **Esc** conserva el hallazgo y devuelve el foco al botón. |
| Cambiar a **Analizar** en móvil | Se muestran las acciones de esa etapa sin desplazamiento horizontal. |
| Emitir un diagnóstico | Aparece el veredicto y queda disponible **Abrir informe final**. |
| Abrir el informe y exportar | La vista imprimible muestra el diagnóstico y permite guardar el PDF desde el navegador. |
| Revisar **Mis consultas** y **Bitácora** | El caso figura como completado y se conservan las acciones registradas. |
| Verificar administración tras integrar #6 | Validar acceso sin sesión, acceso autorizado y persistencia de una edición tras el reinicio. |

El [workflow de CI](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/workflows/ci.yml) comprueba la API, las inferencias y la persistencia de la bitácora al recrear el servicio web. El recorrido grupal en Heroku debe hacerse sobre la versión de entrega.

## Ensayo local

En Chromium se recorrió el caso de fiebre desde el inicio hasta el informe y la bitácora. Se verificó el foco al cerrar con **Esc** y el acceso al informe después de emitir el diagnóstico. Inicio, Mis consultas, el expediente y el informe se revisaron a 320, 390, 768, 1024 y 1440 píxeles. Se generó un PDF A4 desde Chromium.

![Etapa Concluir en un dispositivo de 390 píxeles](../usuario/manual/capturas/07-movil.webp)

## Validación del despliegue

Se verificó la autenticación de administración y la persistencia de una
edición temporal en PostgreSQL al reiniciar el único dyno Basic. Las tres
consultas existentes y sus bitácoras coincidieron antes y después del
reinicio. El caso temporal se eliminó y el catálogo volvió a sus tres casos.
La [ejecución de CD en main](https://github.com/ennero/IA1-Proyecto1_GRUPO7_VACDIC2026/actions/runs/48899631512)
publicó la imagen Docker probada.

## Recorrido en Heroku del 11 de diciembre de 2026

- **Entorno:** [URL pública de Logic Detective](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/), Heroku v8. La v8 actualizó la configuración administrativa sobre la imagen que el pipeline publicó en v7.
- **Caso:** Problema respiratorio, [consulta #4](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/consulta/4).
- **Resultado:** recorrido público aprobado en Chromium. El catálogo mostró tres casos, `/health` respondió `{"status":"ok"}` y las API de casos y consultas respondieron correctamente.

| Comprobación | Resultado observado |
| --- | --- |
| Investigar | Se retomó la consulta, se interrogó a la paciente ficticia y se solicitó la oximetría. La saturación simulada fue de 98 %. Esc conservó el hallazgo y devolvió el foco a **Pruebas**. |
| Analizar | A 390 px se mostraron las acciones sin desplazamiento horizontal. El análisis señaló rinitis alérgica como primera candidata. |
| Concluir e imprimir | El diagnóstico elegido coincidió con el del sistema. Se abrió el informe final y se generó un PDF de tres páginas con Chromium. |
| Mis consultas y bitácora | El caso se mostró como **Completada**. Al volver a abrirlo, la bitácora seguía mostrando las acciones de investigación, diagnóstico e informe. |
| Administración | Sin sesión, `/admin` redirigió al login. Con sesión autenticada, el panel y las vistas de casos, enfermedades y medicamentos devolvieron HTTP 200. |

La consulta respiratoria quedó completada en el historial compartido. Esta ejecución verificó la administración en modo de lectura. La edición temporal y el reinicio del dyno se documentaron en la validación de despliegue anterior.

![Bitácora del caso respiratorio en Heroku](capturas/entrega-m5/humo-m5-bitacora.png)

![Informe final del caso respiratorio en Heroku](capturas/entrega-m5/humo-m5-informe.png)
