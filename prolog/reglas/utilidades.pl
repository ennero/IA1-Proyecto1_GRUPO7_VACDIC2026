:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Predicados auxiliares de listas y recursividad — Contrato inicial (T2.1)
%  Se completa con los predicados recursivos de conteo, filtro y orden en T2.6.
% =============================================================================

% pertenece_lista(Elemento, Lista): verificación recursiva de pertenencia.
pertenece_lista(Elemento, [Elemento | _]).
pertenece_lista(Elemento, [_ | Resto]) :-
    pertenece_lista(Elemento, Resto).

% longitud_lista(Lista, Total): conteo recursivo de elementos.
longitud_lista([], 0).
longitud_lista([_ | Resto], Total) :-
    longitud_lista(Resto, Subtotal),
    Total is Subtotal + 1.
