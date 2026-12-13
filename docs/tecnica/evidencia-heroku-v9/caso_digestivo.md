# Malestar digestivo · Prueba de humo de la consulta 2

[Volver al índice de evidencias](README.md) · Heroku v9 · 12 de diciembre de 2026

**Resultado satisfactorio.** La elección de **Amebiasis intestinal** coincidió con el motor. Chromium recuperó las 17 pistas en orden y comprobó que la bitácora incluía la apertura del informe.

## Recorrido verificado

| Hora UTC | Petición | HTTP |
| --- | --- | --- |
| 23:52:56 | `POST /api/consultas/2/diagnostico` | 200 |
| 23:52:56 | `GET /api/consultas/2/cartas/bitacora` | 200 |
| 23:52:57 | `GET /consulta/2/informe` | 200 |
| 23:52:59 | `GET /api/consultas/2/cartas/bitacora` | 200 |

[Consultar el registro HTTP](router.txt)

## Datos del caso ficticio

> El contenido siguiente reproduce la salida de una simulación académica. No debe usarse con pacientes reales.

| Campo | Valor |
| --- | --- |
| Paciente | Mariana Gómez |
| Edad | 29 años |
| Peso | 64 kg |
| Sexo | Femenino |
| Embarazo | Sí |
| Evolución | 10 días |
| Motivo de consulta | “Dolor abdominal tipo cólico y evacuaciones con moco de diez días de evolución” |
| Alergias | Antiinflamatorio no esteroideo (AINE) |
| Enfermedades crónicas | Hipertensión arterial |
| Tratamiento actual | Paracetamol |

## Diagnósticos evaluados

| Candidata | Nivel | Puntaje |
| --- | --- | ---: |
| Amebiasis intestinal | Alta | 100 |
| Gastritis aguda | Media | 51 |
| Gastroenteritis viral | Descartada | 0 |
| Intoxicación alimentaria | Descartada | 0 |

### Posibles complicaciones indicadas por el sistema

- Absceso hepático amebiano
- Colitis amebiana fulminante

## Contradicciones detectadas

| Tipo | Declaración | Contraste |
| --- | --- | --- |
| Entre declaraciones | La paciente afirma haber bebido únicamente agua embotellada y purificada | Su esposo comenta que durante una visita familiar bebieron agua de grifo sin hervir y frescos naturales |
| Declaración vs. evidencia | La paciente niega haber observado sangre en las evacuaciones | Presencia de sangre visible en las evacuaciones |
| Declaración vs. evidencia | La paciente asegura que su temperatura ha estado completamente normal toda la semana | Febrícula (37.5 a 37.9 °C) |

## Tratamiento registrado por el simulador

- ⚠ El caso presenta señales de alarma: el paciente debe ser referido a un médico.
- Presencia de sangre visible en las evacuaciones
- **Paromomicina 250 mg cápsulas** · paromomicina · `aminoglucosidos` · 25 a 35 mg/kg/día divididos en 3 tomas durante 5 días.

### Descartes del simulador

| Medicamento | Motivo | Dato registrado | Alternativa mostrada |
| --- | --- | --- | --- |
| Metronidazol 500 mg tabletas | Embarazo | Embarazo en curso | Paromomicina 250 mg cápsulas (paromomicina) |
| Tinidazol 500 mg tabletas | Embarazo | Embarazo en curso | Paromomicina 250 mg cápsulas (paromomicina) |

## Reglas activadas

### Diagnóstico

- Compatibilidad clínica por presencia de síntomas cardinales de la enfermedad
- Respaldo diagnóstico por acumulación de evidencias clínicas relacionadas
- Compatibilidad epidemiológica por antecedentes y factores de riesgo presentes
- Compatibilidad cronológica con la ventana de evolución típica de la enfermedad
- Cumplimiento del umbral de criterios mínimos de diagnóstico
- Descarte de enfermedad candidata por cumplimiento de un criterio de exclusión
- Permanencia de enfermedad candidata como no descartable ante ausencia de exclusión
- Identificación de enfermedades asociadas o complicaciones potenciales
- Clasificación del nivel de probabilidad diagnóstica según puntaje ponderado
- Selección del diagnóstico más probable por puntaje máximo entre candidatas no descartadas
- Detección de contradicción entre declaraciones sobre un mismo hecho con valores opuestos
- Detección de contradicción entre una declaración verbal y la evidencia clínica objetiva
- Activación de referencia médica obligatoria por presencia de signo o síntoma de alarma

### Tratamiento

- Identificación de medicamentos indicados para el diagnóstico más probable
- Descarte de medicamento contraindicado durante el embarazo en curso
- Recomendación de tratamiento seguro y sugerencia de alternativa con distinto principio activo
- Activación de referencia médica obligatoria por presencia de signo o síntoma de alarma
