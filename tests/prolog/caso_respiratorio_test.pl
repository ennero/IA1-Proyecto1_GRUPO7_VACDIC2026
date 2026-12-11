:- encoding(utf8).
:- use_module(library(plunit)).
:- begin_tests(caso_respiratorio).

test(los_hechos_del_caso_admiten_clausulas_distribuidas) :-
    forall(
        ( source_file(user:caso(caso_respiratorio, _, _, _), Archivo),
          source_file(user:Hecho, Archivo)
        ),
        ( assertion(predicate_property(user:Hecho, dynamic)),
          assertion(predicate_property(user:Hecho, discontiguous))
        )).

test(paciente_y_restriccion_documentados) :-
    user:paciente(caso_respiratorio, _, Edad, Peso, f, no),
    assertion(Edad > 0),
    assertion(Peso > 0),
    assertion(user:alergia(caso_respiratorio, loratadina)),
    assertion(user:tratamiento_actual(caso_respiratorio, salbutamol)).

test(cobertura_minima_del_caso) :-
    Caso = caso_respiratorio,
    setof(Id, user:candidata(Caso, Id), Candidatas),
    setof(Id, Tipo^Estado^(user:evidencia(Caso, Id, Tipo, Estado)), Evidencias),
    setof(Id, Tipo^(user:antecedente(Caso, Id, Tipo)), Antecedentes),
    setof(Id, Emisor^Sobre^Valor^(user:declaracion(Caso, Id, Emisor, Sobre, Valor)), Declaraciones),
    length(Candidatas, TotalCandidatas),
    length(Evidencias, TotalEvidencias),
    length(Antecedentes, TotalAntecedentes),
    length(Declaraciones, TotalDeclaraciones),
    assertion(TotalCandidatas >= 4),
    assertion(TotalEvidencias >= 10),
    assertion(TotalAntecedentes >= 5),
    assertion(TotalDeclaraciones >= 5).

test(declaraciones_con_objetivo_y_texto) :-
    Caso = caso_respiratorio,
    forall(user:declaracion(Caso, Id, _, Sobre, _),
        ( assertion(user:texto(Id, _)),
          assertion((user:evidencia(Caso, Sobre, _, _); user:antecedente(Caso, Sobre, _)))
        )).

test(contradicciones_en_los_hechos) :-
    Caso = caso_respiratorio,
    assertion(user:declaracion(Caso, decl_niega_polen, paciente, exposicion_polen, no)),
    assertion(user:declaracion(Caso, decl_confirma_polen, familiar, exposicion_polen, si)),
    assertion(user:declaracion(Caso, decl_niega_estornudos, paciente, estornudos, no)),
    assertion(user:evidencia(Caso, estornudos, sintoma, presente)).

test(pruebas_visibles_y_cronologia_valida) :-
    Caso = caso_respiratorio,
    user:dias_evolucion(Caso, Duracion),
    forall(user:evidencia(Caso, Id, prueba, _),
        assertion(user:resultado_prueba(Caso, Id, _))),
    forall(user:inicio_evidencia(Caso, Id, Dia),
        ( assertion(user:evidencia(Caso, Id, _, presente)),
          assertion(between(1, Duracion, Dia))
        )).

:- end_tests(caso_respiratorio).
