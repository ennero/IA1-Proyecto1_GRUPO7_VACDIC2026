:- encoding(utf8).
:- begin_tests(inferencia).

% Resultados de los tres casos ficticios documentados en docs/*_esperado.md
% y docs/qa/caso-respiratorio.md.

test(compatibilidad_por_sintomas,
     set(Enfermedad == [covid19, dengue, faringitis_bacteriana, influenza])) :-
    compatible_por_sintomas(caso_fiebre, Enfermedad).

test(compatibilidad_por_antecedentes,
     set(Enfermedad == [amebiasis, intoxicacion_alimentaria])) :-
    compatible_por_antecedentes(caso_digestivo, Enfermedad).

test(compatibilidad_por_evolucion, set(Enfermedad == [amebiasis, gastritis])) :-
    compatible_por_evolucion(caso_digestivo, Enfermedad).

test(criterios_minimos_de_las_candidatas_principales) :-
    forall(member(Caso-Enfermedad, [caso_fiebre-influenza,
                                   caso_digestivo-amebiasis,
                                   caso_respiratorio-rinitis_alergica]),
           assertion(cumple_criterios_minimos(Caso, Enfermedad))).

test(descartes_por_evidencia,
     set(Enfermedad-Evidencia == [covid19-prueba_covid_negativa,
                                  faringitis_bacteriana-prueba_estreptococo_negativa])) :-
    diagnostico_descartado(caso_fiebre, Enfermedad, Evidencia).

test(alternativas_sin_exclusion,
     set(Enfermedad == [resfriado_comun, rinitis_alergica])) :-
    no_descartable(caso_respiratorio, Enfermedad).

test(contradiccion_entre_declaraciones, set(Decl1-Decl2 == [decl_niega_polen-decl_confirma_polen])) :-
    contradiccion_declaraciones(caso_respiratorio, Decl1, Decl2).

test(contradiccion_con_evidencia,
     set(Decl-Evidencia == [decl_niega_fiebre_digestivo-febricula,
                            decl_niega_sangre_heces-sangre_en_heces])) :-
    contradiccion_evidencia(caso_digestivo, Decl, Evidencia).

test(alarma_en_caso_digestivo, set(Evidencia == [sangre_en_heces])) :-
    alarma(caso_digestivo, Evidencia).

test(sin_alarma_en_caso_respiratorio, [fail]) :-
    alarma(caso_respiratorio, _).

test(referencia_en_caso_digestivo) :-
    once(requiere_referencia(caso_digestivo)).

test(sin_referencia_en_caso_fiebre, [fail]) :-
    requiere_referencia(caso_fiebre).

test(evidencias_de_influenza, true(Evidencias == Esperadas)) :-
    once(evidencias_de(caso_fiebre, influenza, Evidencias)),
    Esperadas = [fiebre, tos, mialgias, cefalea, fatiga, odinofagia,
                 rinorrea_acuosa, escalofrios, prueba_influenza_positiva].

test(complicaciones_de_amebiasis,
     set(Complicacion == [absceso_hepatico_amebiano, colitis_fulminante])) :-
    complicacion_posible(caso_digestivo, amebiasis, Complicacion).

test(probabilidad_descartada, set(Enfermedad == [covid19, faringitis_bacteriana])) :-
    probabilidad(caso_fiebre, Enfermedad, descartada, 0).

test(primer_diagnostico_de_cada_caso) :-
    forall(member(Caso-Esperado, [caso_fiebre-influenza,
                                  caso_digestivo-amebiasis,
                                  caso_respiratorio-rinitis_alergica]),
           (findall(Enfermedad, diagnostico_mas_probable(Caso, Enfermedad), Obtenidos),
            assertion(Obtenidos == [Esperado]),
            assertion(probabilidad(Caso, Esperado, alta, _)))).

test(indicaciones_del_catalogo,
     set(Medicamento == [metronidazol_500, paromomicina_250, tinidazol_500])) :-
    medicamento_indicado(caso_digestivo, Medicamento).

test(exclusiones_farmacologicas_por_caso) :-
    assertion(medicamento_descartado(caso_fiebre, ibuprofeno_400, contraindicacion, dengue)),
    assertion(medicamento_descartado(caso_digestivo, metronidazol_500, embarazo, embarazo)),
    assertion(medicamento_descartado(caso_respiratorio, loratadina_10, alergia, loratadina)),
    assertion(medicamento_descartado(caso_respiratorio, pseudoefedrina_60, interaccion, salbutamol)).

test(alternativa_diferente_por_alergia, set(Alternativa == [cetirizina_10])) :-
    alternativa(caso_respiratorio, loratadina_10, Alternativa).

test(tratamiento_filtra_medicamentos_descartados,
     true(Medicamentos == [oseltamivir_75, paracetamol_500])) :-
    once(tratamiento_recomendado(caso_fiebre, Recomendados)),
    msort(Recomendados, Medicamentos).

test(explicacion_incluye_criterios_y_alertas) :-
    once(explicacion(caso_digestivo, amebiasis, Diagnostico)),
    assertion(memberchk(r04, Diagnostico)),
    assertion(memberchk(r13, Diagnostico)),
    once(explicacion(caso_digestivo, tratamiento, Tratamiento)),
    assertion(memberchk(r18, Tratamiento)),
    assertion(memberchk(r20, Tratamiento)).

:- end_tests(inferencia).
