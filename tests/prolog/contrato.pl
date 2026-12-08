:- encoding(utf8).
:- use_module(library(plunit)).
:- begin_tests(contrato_de_inferencia).

predicado_inferido(compatible_por_sintomas/2).
predicado_inferido(compatible_por_antecedentes/2).
predicado_inferido(compatible_por_evolucion/2).
predicado_inferido(cumple_criterios_minimos/2).
predicado_inferido(diagnostico_descartado/3).
predicado_inferido(no_descartable/2).
predicado_inferido(contradiccion_declaraciones/3).
predicado_inferido(contradiccion_evidencia/3).
predicado_inferido(alarma/2).
predicado_inferido(requiere_referencia/1).
predicado_inferido(evidencias_de/3).
predicado_inferido(complicacion_posible/3).
predicado_inferido(probabilidad/4).
predicado_inferido(diagnostico_mas_probable/2).
predicado_inferido(medicamento_indicado/2).
predicado_inferido(medicamento_descartado/4).
predicado_inferido(alternativa/3).
predicado_inferido(explicacion/3).

test(predicado_disponible, [forall(predicado_inferido(Firma))]) :-
    assertion(current_predicate(user:Firma)).

:- end_tests(contrato_de_inferencia).
