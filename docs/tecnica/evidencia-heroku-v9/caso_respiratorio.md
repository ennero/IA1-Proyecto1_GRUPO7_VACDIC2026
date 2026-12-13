# Problema respiratorio · Prueba de humo de la consulta 12

[Volver al índice de evidencias](README.md) · Heroku v9 · 12 de diciembre de 2026

**Resultado satisfactorio.** La elección de **Rinitis alérgica** coincidió con el motor. Chromium recuperó las 17 pistas en orden y comprobó que la bitácora incluía la apertura del informe.

## Recorrido verificado

| Hora UTC | Petición | HTTP |
| --- | --- | --- |
| 23:52:47 | `POST /api/consultas/12/diagnostico` | 200 |
| 23:52:48 | `GET /api/consultas/12/cartas/bitacora` | 200 |
| 23:52:49 | `GET /consulta/12/informe` | 200 |
| 23:52:51 | `GET /api/consultas/12/cartas/bitacora` | 200 |

[Consultar el registro HTTP](router.txt)

## Datos del caso ficticio

> El contenido siguiente reproduce la salida de una simulación académica. No debe usarse con pacientes reales.

| Campo | Valor |
| --- | --- |
| Paciente | Lucía Robles |
| Edad | 27 años |
| Peso | 63 kg |
| Sexo | Femenino |
| Embarazo | No |
| Evolución | 3 días |
| Motivo de consulta | “Estornudos y congestión nasal después de pasar tiempo al aire libre” |
| Alergias | Loratadina |
| Enfermedades crónicas | Asma |
| Tratamiento actual | Salbutamol |

## Diagnósticos evaluados

| Candidata | Nivel | Puntaje |
| --- | --- | ---: |
| Rinitis alérgica | Alta | 100 |
| Resfriado común | Media | 65 |
| sinusitis | Descartada | 0 |
| Bronquitis | Descartada | 0 |

### Posibles complicaciones indicadas por el sistema

- Sinusitis aguda secundaria
- Exacerbación aguda de asma bronquial

## Contradicciones detectadas

| Tipo | Declaración | Contraste |
| --- | --- | --- |
| Entre declaraciones | La paciente niega haber estado expuesta a polen al inicio del episodio | Su hermana refiere que estuvieron en un parque con polvo de polen visible |
| Declaración vs. evidencia | La paciente afirma que no ha estornudado durante este episodio | Estornudos |

## Tratamiento registrado por el simulador

- **Cetirizina 10 mg tabletas** · cetirizina · `antihistaminico` · 10 mg una vez al día.
- **Fluticasona 50 mcg spray nasal** · fluticasona · `corticoide_nasal` · 2 aplicaciones en cada fosa nasal una vez al día.

### Descartes del simulador

| Medicamento | Motivo | Dato registrado | Alternativa mostrada |
| --- | --- | --- | --- |
| Loratadina 10 mg tabletas | Alergia | Loratadina | Cetirizina 10 mg tabletas (cetirizina) |
| Pseudoefedrina 60 mg tabletas | Interacción | Salbutamol | Fluticasona 50 mcg spray nasal (fluticasona) |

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
- Descarte de medicamento por alergia del paciente al principio activo o a su familia
- Descarte de medicamento por interacción con el tratamiento actual del paciente
- Recomendación de tratamiento seguro y sugerencia de alternativa con distinto principio activo
