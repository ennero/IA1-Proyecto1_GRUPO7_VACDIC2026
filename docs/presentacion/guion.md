# Guion de la presentación (máximo 5 minutos)

Presenta el Product Owner. Diapositivas: [presentacion.pdf](presentacion.pdf), exportadas desde Canva.

## Antes de empezar

- Abrir la [aplicación](https://logic-detective-grupo7-26b8eca6420d.herokuapp.com/) y comprobar que carga y que muestra la última versión.
- Comprobar en **Administración** que no queden casos de prueba.
- Tener lista una copia local (`docker compose up`) por si falla la red.
- Abrir el caso de fiebre una vez, para saber dónde está cada botón.

## Guion

| Tiempo | Diapositiva | Qué decir |
| :---: | :--- | :--- |
| 0:00 – 0:15 | 1. Portada | «Somos el Grupo 7. Logic Detective es un sistema experto para practicar diagnóstico y selección segura de medicamentos.» |
| 0:15 – 0:40 | 2. El problema | «Varias enfermedades se parecen, el paciente omite cosas y un medicamento común puede ser peligroso. Con dengue sin descartar, el ibuprofeno está contraindicado.» |
| 0:40 – 1:00 | 3. Para quién es | «Está pensado para estudiantes y docentes. La alternativa es un caso en papel, que entrega todo de una vez y no explica los descartes. Aquí hay que investigar, se compara el diagnóstico y cada decisión queda explicada.» |
| 1:00 – 1:20 | 4. La solución | «Tres casos clínicos, 12 enfermedades, 26 medicamentos y 20 reglas.» |
| 1:20 – 1:40 | 5. Investigar | «La información no se entrega de una vez: se pregunta, se examina y se piden pruebas.» |
| 1:40 – 2:00 | 6. Prolog razona | «Python presenta y conecta. Todo lo que se deduce se deduce en Prolog.» |
| 2:00 – 2:20 | 7. Resultado explicado | «Aquí el usuario eligió dengue y el sistema concluyó influenza. Muestra la diferencia y el tratamiento.» |
| 2:20 – 2:30 | 8. Cierre | «Además se administra desde la web y está publicado. Vamos a verlo en vivo.» |
| 2:30 – 5:00 | Demostración | Seguir los pasos de abajo. |

## Demostración (2 min 30 s)

1. **Inicio:** abrir **Fiebre y dolor de cuerpo**.
2. **Investigar:** hacer una pregunta, examinar un síntoma y solicitar una prueba. Decir que la información se descubre poco a poco.
3. **Analizar:** abrir las probabilidades. Influenza queda en nivel alto (100) y dengue en medio (61).
4. **Diagnosticar:** elegir influenza y mostrar la coincidencia con el sistema y las complicaciones posibles.
5. **Informe final:** mostrar el tratamiento (paracetamol y oseltamivir) y los descartados. El ibuprofeno se descarta porque **todavía no se puede descartar dengue**.

## Si preguntan por el módulo administrativo

Demostración del efecto de un hecho nuevo. Hacerla preferiblemente en la copia local.

1. En **Administración**, agregar al caso de fiebre una **Nueva prueba** con identificador `prueba_ns1_negativa` y estado `presente`.
2. Volver a la consulta: dengue pasa a **descartada** y el ibuprofeno entra en el tratamiento.
3. **Eliminar la prueba** al terminar.

## Preguntas probables

| Pregunta | Respuesta corta |
| :--- | :--- |
| ¿Dónde está la inteligencia artificial? | En el motor de Prolog: hechos, reglas e inferencia explicable. |
| ¿Qué ocurre si faltan evidencias o hay empate? | Prolog exige los mínimos y un máximo único entre las candidatas sin exclusiones. En caso inconcluso se abstiene y activa la referencia. |
| ¿Python decide algo del diagnóstico? | No. Consulta a Prolog y muestra el resultado. |
| ¿Por qué no basta un síntoma? | Cada enfermedad tiene un criterio mínimo (`criterio_minimo/3`). |
| ¿Dónde se usa negación? | En `no_descartable/2` y en el tratamiento seguro, con `\+`. |
| ¿Los cambios del administrador sobreviven un reinicio? | Sí. Se guardan en PostgreSQL y se cargan al arrancar. |
| ¿Qué quedó fuera? | El sistema de puntuación y el cálculo de dosis por peso, ambos opcionales. |
