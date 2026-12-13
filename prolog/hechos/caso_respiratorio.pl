:- encoding(utf8).

:- multifile caso/4, paciente/6, alergia/2, enfermedad_cronica/2,
    tratamiento_actual/2, candidata/2, evidencia/4, resultado_prueba/3,
    inicio_evidencia/3, dias_evolucion/2, antecedente/3, declaracion/5, texto/2.
:- dynamic caso/4, paciente/6, alergia/2, enfermedad_cronica/2,
    tratamiento_actual/2, candidata/2, evidencia/4, resultado_prueba/3,
    inicio_evidencia/3, dias_evolucion/2, antecedente/3, declaracion/5, texto/2.
:- discontiguous caso/4, paciente/6, alergia/2, enfermedad_cronica/2,
    tratamiento_actual/2, candidata/2, evidencia/4, resultado_prueba/3,
    inicio_evidencia/3, dias_evolucion/2, antecedente/3, declaracion/5, texto/2.

% Paciente y hallazgos ficticios para el caso académico.

caso(caso_respiratorio, 'Problema respiratorio',
    'Estornudos y congestión nasal después de pasar tiempo al aire libre', intermedio).
paciente(caso_respiratorio, 'Lucía Robles', 27, 63, f, no).
alergia(caso_respiratorio, loratadina).
enfermedad_cronica(caso_respiratorio, asma).
tratamiento_actual(caso_respiratorio, salbutamol).

candidata(caso_respiratorio, resfriado_comun).
candidata(caso_respiratorio, rinitis_alergica).
candidata(caso_respiratorio, sinusitis).
candidata(caso_respiratorio, bronquitis).

evidencia(caso_respiratorio, estornudos, sintoma, presente).
evidencia(caso_respiratorio, rinorrea_acuosa, sintoma, presente).
evidencia(caso_respiratorio, prurito_nasal, sintoma, presente).
evidencia(caso_respiratorio, prurito_ocular, sintoma, presente).
evidencia(caso_respiratorio, congestion_nasal, sintoma, presente).
evidencia(caso_respiratorio, lagrimeo, signo, presente).
evidencia(caso_respiratorio, fiebre, signo, ausente).
evidencia(caso_respiratorio, dolor_facial, sintoma, ausente).
evidencia(caso_respiratorio, tos, sintoma, ausente).
evidencia(caso_respiratorio, disnea, sintoma, ausente).
evidencia(caso_respiratorio, sibilancias, signo, ausente).
evidencia(caso_respiratorio, oximetria_normal, prueba, presente).

resultado_prueba(caso_respiratorio, oximetria_normal,
    'Saturación de oxígeno de 98 % en aire ambiente durante la evaluación simulada').

inicio_evidencia(caso_respiratorio, estornudos, 1).
inicio_evidencia(caso_respiratorio, rinorrea_acuosa, 1).
inicio_evidencia(caso_respiratorio, prurito_nasal, 1).
inicio_evidencia(caso_respiratorio, prurito_ocular, 1).
inicio_evidencia(caso_respiratorio, congestion_nasal, 2).
inicio_evidencia(caso_respiratorio, lagrimeo, 2).
inicio_evidencia(caso_respiratorio, oximetria_normal, 3).
dias_evolucion(caso_respiratorio, 3).

antecedente(caso_respiratorio, exposicion_polen, exposicion).
antecedente(caso_respiratorio, exposicion_polvo, exposicion).
antecedente(caso_respiratorio, episodios_estacionales_previos, otro).
antecedente(caso_respiratorio, familiar_con_alergia_estacional, otro).
antecedente(caso_respiratorio, asma, cronico).

declaracion(caso_respiratorio, decl_niega_polen, paciente, exposicion_polen, no).
declaracion(caso_respiratorio, decl_confirma_polen, familiar, exposicion_polen, si).
declaracion(caso_respiratorio, decl_niega_estornudos, paciente, estornudos, no).
declaracion(caso_respiratorio, decl_refiere_prurito, paciente, prurito_nasal, si).
declaracion(caso_respiratorio, decl_observo_rinorrea, familiar, rinorrea_acuosa, si).
declaracion(caso_respiratorio, decl_niega_disnea, paciente, disnea, no).
declaracion(caso_respiratorio, decl_refiere_prurito_ocular, paciente, prurito_ocular, si).

texto(resfriado_comun, 'Resfriado común').
texto(rinitis_alergica, 'Rinitis alérgica').
texto(sinusitis, 'Sinusitis').
texto(bronquitis, 'Bronquitis').
texto(loratadina, 'Loratadina').
texto(asma, 'Asma').
texto(salbutamol, 'Salbutamol').
texto(estornudos, 'Estornudos').
texto(rinorrea_acuosa, 'Secreción nasal acuosa').
texto(prurito_nasal, 'Picor de nariz').
texto(prurito_ocular, 'Picor de ojos').
texto(congestion_nasal, 'Congestión nasal').
texto(lagrimeo, 'Lagrimeo').
texto(fiebre, 'Fiebre').
texto(dolor_facial, 'Dolor facial').
texto(tos, 'Tos').
texto(disnea, 'Dificultad para respirar').
texto(sibilancias, 'Sibilancias').
texto(oximetria_normal, 'Oximetría en aire ambiente').
texto(exposicion_polen, 'Exposición a polen en un parque').
texto(exposicion_polvo, 'Exposición frecuente a polvo').
texto(episodios_estacionales_previos, 'Episodios similares en temporadas anteriores').
texto(familiar_con_alergia_estacional, 'Antecedente familiar de alergia estacional').
texto(decl_niega_polen, 'La paciente niega haber estado expuesta a polen al inicio del episodio').
texto(decl_confirma_polen, 'Su hermana refiere que estuvieron en un parque con polvo de polen visible').
texto(decl_niega_estornudos, 'La paciente afirma que no ha estornudado durante este episodio').
texto(decl_refiere_prurito, 'La paciente refiere picor de nariz').
texto(decl_observo_rinorrea, 'Su hermana observó secreción nasal acuosa').
texto(decl_niega_disnea, 'La paciente niega dificultad para respirar').
texto(decl_refiere_prurito_ocular, 'La paciente comenta que también le pican los ojos').
