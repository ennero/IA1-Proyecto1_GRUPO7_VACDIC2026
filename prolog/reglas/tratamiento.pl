:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de tratamiento y seguridad farmacológica — Contrato ejecutable (T2.1)
%  Las reglas reales de inferencia se implementan en T2.7 sin cambiar firmas.
%
%  Predicados cubiertos (sección 4.4 de docs/convenciones.md):
%   14. medicamento_indicado(CasoId, MedId)
%   15. medicamento_descartado(CasoId, MedId, Motivo, Detalle)
%       y alternativa(CasoId, MedIdDescartado, MedIdAlternativo)
%    —  tratamiento_recomendado(CasoId, ListaMedIds)
% =============================================================================

% 14. medicamento_indicado(CasoId, MedId)
medicamento_indicado(caso_fiebre, paracetamol_500).
medicamento_indicado(caso_fiebre, sales_rehidratacion_oral).

medicamento_indicado(caso_digestivo, metronidazol_500).
medicamento_indicado(caso_digestivo, tinidazol_500).
medicamento_indicado(caso_digestivo, paromomicina_250).

medicamento_indicado(caso_respiratorio, loratadina_10).
medicamento_indicado(caso_respiratorio, cetirizina_10).
medicamento_indicado(caso_respiratorio, fluticasona_nasal).
medicamento_indicado(caso_respiratorio, pseudoefedrina_60).

% 15a. medicamento_descartado(CasoId, MedId, Motivo, Detalle)
%      Motivo permitido: alergia | contraindicacion | edad | embarazo | interaccion
medicamento_descartado(caso_fiebre, ibuprofeno_400, contraindicacion, dengue).
medicamento_descartado(caso_fiebre, acido_acetilsalicilico_500, edad, 16).

medicamento_descartado(caso_digestivo, metronidazol_500, embarazo, embarazo).
medicamento_descartado(caso_digestivo, tinidazol_500, embarazo, embarazo).

medicamento_descartado(caso_respiratorio, loratadina_10, alergia, loratadina).
medicamento_descartado(caso_respiratorio, pseudoefedrina_60, interaccion, salbutamol).

% 15b. alternativa(CasoId, MedIdDescartado, MedIdAlternativo)
alternativa(caso_fiebre, ibuprofeno_400, paracetamol_500).
alternativa(caso_fiebre, acido_acetilsalicilico_500, paracetamol_500).

alternativa(caso_digestivo, metronidazol_500, paromomicina_250).
alternativa(caso_digestivo, tinidazol_500, paromomicina_250).

alternativa(caso_respiratorio, loratadina_10, cetirizina_10).
alternativa(caso_respiratorio, pseudoefedrina_60, fluticasona_nasal).

% tratamiento_recomendado(CasoId, ListaMedIds)
tratamiento_recomendado(caso_fiebre, [paracetamol_500, sales_rehidratacion_oral]).
tratamiento_recomendado(caso_digestivo, [paromomicina_250]).
tratamiento_recomendado(caso_respiratorio, [cetirizina_10, fluticasona_nasal]).
