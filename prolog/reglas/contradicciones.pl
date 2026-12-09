:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de contradicciones y síntomas de alarma — Contrato ejecutable (T2.1)
%  Las reglas reales de inferencia se implementan en T2.7 sin cambiar firmas.
%
%  Predicados cubiertos (sección 4.4 de docs/convenciones.md):
%    7. contradiccion_declaraciones(CasoId, DeclId1, DeclId2)
%    8. contradiccion_evidencia(CasoId, DeclId, EvidenciaId)
%    9. alarma(CasoId, EvidenciaId) y requiere_referencia(CasoId)
% =============================================================================

% 7. contradiccion_declaraciones(CasoId, DeclId1, DeclId2)
contradiccion_declaraciones(caso_fiebre, decl_niega_viaje, decl_confirma_viaje).
contradiccion_declaraciones(caso_digestivo, decl_niega_agua_pozo, decl_confirma_agua_pozo).
contradiccion_declaraciones(caso_respiratorio, decl_niega_polen, decl_confirma_polen).

% 8. contradiccion_evidencia(CasoId, DeclId, EvidenciaId)
contradiccion_evidencia(caso_fiebre, decl_niega_fiebre, fiebre).
contradiccion_evidencia(caso_digestivo, decl_niega_sangre_heces, sangre_en_heces).
contradiccion_evidencia(caso_respiratorio, decl_niega_estornudos, estornudos).

% 9. alarma(CasoId, EvidenciaId) y requiere_referencia(CasoId)
alarma(caso_digestivo, sangre_en_heces).
requiere_referencia(caso_digestivo).
