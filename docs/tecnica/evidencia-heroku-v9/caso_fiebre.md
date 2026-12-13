# Fiebre y dolor de cuerpo · Prueba de humo de la consulta 1

[Volver al índice de evidencias](README.md) · Heroku v9 · 12 de diciembre de 2026

**Resultado satisfactorio.** La elección de **Influenza** coincidió con el motor. Chromium recuperó las 17 pistas en orden y comprobó que la bitácora incluía la apertura del informe.

## Recorrido verificado

| Hora UTC | Petición | HTTP |
| --- | --- | --- |
| 23:52:37 | `POST /api/consultas/1/diagnostico` | 200 |
| 23:52:38 | `GET /api/consultas/1/cartas/bitacora` | 200 |
| 23:52:41 | `GET /consulta/1/informe` | 200 |
| 23:52:42 | `GET /api/consultas/1/cartas/bitacora` | 200 |

[Consultar el registro HTTP](router.txt)

## Datos del caso ficticio

> El contenido siguiente reproduce la salida de una simulación académica. No debe usarse con pacientes reales.

| Campo | Valor |
| --- | --- |
| Paciente | Carlos Méndez |
| Edad | 15 años |
| Peso | 56 kg |
| Sexo | Masculino |
| Embarazo | No aplica |
| Evolución | 3 días |
| Motivo de consulta | “Fiebre alta de inicio súbito, tos seca y dolor muscular generalizado” |
| Alergias | Antibiótico betalactámico (penicilinas) |
| Enfermedades crónicas | Rinitis alérgica |
| Tratamiento actual | Cetirizina |

## Diagnósticos evaluados

| Candidata | Nivel | Puntaje |
| --- | --- | ---: |
| Influenza | Alta | 100 |
| Dengue | Media | 61 |
| COVID-19 | Descartada | 0 |
| Faringitis bacteriana | Descartada | 0 |

### Posibles complicaciones indicadas por el sistema

- Neumonía bacteriana secundaria
- Exacerbación aguda de asma bronquial

## Contradicciones detectadas

| Tipo | Declaración | Contraste |
| --- | --- | --- |
| Entre declaraciones | El paciente asegura que no salió de la ciudad en las últimas dos semanas | Su madre indica que viajaron a una finca en la costa sur con abundantes mosquitos hace cinco días |
| Declaración vs. evidencia | El paciente afirma que no ha tenido fiebre, únicamente sensación de frío | Fiebre |
| Declaración vs. evidencia | El paciente niega haber tenido tos durante estos días | Tos |

## Tratamiento registrado por el simulador

- **Paracetamol 500 mg tabletas** · paracetamol · `analgesico_antipiretico` · 500 mg a 1 g cada 6 a 8 horas. Máximo 3 g al día.
- **Oseltamivir 75 mg cápsulas** · oseltamivir · `antiviral_neuraminidasa` · 75 mg cada 12 horas durante 5 días, idealmente en las primeras 48 horas.

> La entrada `dormir2 sueno barrios 8 horas` figuraba en el informe original. Se conserva como una anomalía del catálogo durante la prueba.

### Descartes del simulador

| Medicamento | Motivo | Dato registrado | Alternativa mostrada |
| --- | --- | --- | --- |
| Ibuprofeno 400 mg tabletas | Contraindicación | Dengue | Paracetamol 500 mg tabletas (paracetamol) |
| Naproxeno 250 mg tabletas | Contraindicación | Dengue | Paracetamol 500 mg tabletas (paracetamol) |
| Naproxeno 250 mg tabletas | Edad | 16 | Paracetamol 500 mg tabletas (paracetamol) |
| Ácido acetilsalicílico 500 mg tabletas | Contraindicación | Dengue | Paracetamol 500 mg tabletas (paracetamol) |
| Ácido acetilsalicílico 500 mg tabletas | Edad | 16 | Paracetamol 500 mg tabletas (paracetamol) |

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

### Tratamiento

- Identificación de medicamentos indicados para el diagnóstico más probable
- Descarte de medicamento por contraindicación con el diagnóstico, enfermedad crónica o candidata no descartable
- Descarte de medicamento por edad del paciente inferior a la edad mínima segura
- Recomendación de tratamiento seguro y sugerencia de alternativa con distinto principio activo
