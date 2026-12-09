:- encoding(utf8).
% =============================================================================
%  Logic Detective: Diagnóstico y Farmacia
%  Reglas de diagnóstico — Contrato ejecutable con datos fijos (T2.1)
%  Las reglas reales de inferencia se implementan en T2.6 sin cambiar firmas.
%
%  Predicados cubiertos (sección 4.4 de docs/convenciones.md):
%    1. compatible_por_sintomas(CasoId, Enfermedad)
%    2. compatible_por_antecedentes(CasoId, Enfermedad)
%    3. compatible_por_evolucion(CasoId, Enfermedad)
%    4. cumple_criterios_minimos(CasoId, Enfermedad)
%    5. diagnostico_descartado(CasoId, Enfermedad, EvidenciaId)
%    6. no_descartable(CasoId, Enfermedad)
%   10. evidencias_de(CasoId, Enfermedad, ListaEvidencias)
%   11. complicacion_posible(CasoId, Enfermedad, Complicacion)
%   12. probabilidad(CasoId, Enfermedad, Nivel, Puntaje)
%   13. diagnostico_mas_probable(CasoId, Enfermedad)
%    —  linea_temporal(CasoId, ListaOrdenada)
% =============================================================================

% 1. compatible_por_sintomas(CasoId, Enfermedad)
compatible_por_sintomas(caso_fiebre, dengue).
compatible_por_sintomas(caso_fiebre, influenza).
compatible_por_sintomas(caso_digestivo, amebiasis).
compatible_por_sintomas(caso_digestivo, gastroenteritis_viral).
compatible_por_sintomas(caso_respiratorio, rinitis_alergica).
compatible_por_sintomas(caso_respiratorio, resfriado_comun).

% 2. compatible_por_antecedentes(CasoId, Enfermedad)
compatible_por_antecedentes(caso_fiebre, dengue).
compatible_por_antecedentes(caso_digestivo, amebiasis).
compatible_por_antecedentes(caso_respiratorio, rinitis_alergica).

% 3. compatible_por_evolucion(CasoId, Enfermedad)
compatible_por_evolucion(caso_fiebre, dengue).
compatible_por_evolucion(caso_fiebre, influenza).
compatible_por_evolucion(caso_digestivo, amebiasis).
compatible_por_evolucion(caso_digestivo, gastritis).
compatible_por_evolucion(caso_respiratorio, rinitis_alergica).
compatible_por_evolucion(caso_respiratorio, resfriado_comun).

% 4. cumple_criterios_minimos(CasoId, Enfermedad)
cumple_criterios_minimos(caso_fiebre, dengue).
cumple_criterios_minimos(caso_digestivo, amebiasis).
cumple_criterios_minimos(caso_respiratorio, rinitis_alergica).

% 5. diagnostico_descartado(CasoId, Enfermedad, EvidenciaId)
diagnostico_descartado(caso_fiebre, faringitis_bacteriana, prueba_ns1_positiva).
diagnostico_descartado(caso_digestivo, intoxicacion_alimentaria, prueba_copro_ameba).
diagnostico_descartado(caso_respiratorio, bronquitis, tos).

% 6. no_descartable(CasoId, Enfermedad)
no_descartable(caso_fiebre, dengue).
no_descartable(caso_fiebre, influenza).
no_descartable(caso_fiebre, covid19).
no_descartable(caso_digestivo, amebiasis).
no_descartable(caso_digestivo, gastroenteritis_viral).
no_descartable(caso_digestivo, gastritis).
no_descartable(caso_respiratorio, rinitis_alergica).
no_descartable(caso_respiratorio, resfriado_comun).
no_descartable(caso_respiratorio, sinusitis).

% 10. evidencias_de(CasoId, Enfermedad, ListaEvidencias)
evidencias_de(caso_fiebre, dengue, [fiebre, dolor_retroocular, mialgias, prueba_ns1_positiva]).
evidencias_de(caso_fiebre, influenza, [fiebre, mialgias]).
evidencias_de(caso_fiebre, covid19, [fiebre, mialgias]).
evidencias_de(caso_fiebre, faringitis_bacteriana, [fiebre]).

evidencias_de(caso_digestivo, amebiasis, [dolor_abdominal, diarrea_con_moco, sangre_en_heces, prueba_copro_ameba]).
evidencias_de(caso_digestivo, gastroenteritis_viral, [dolor_abdominal]).
evidencias_de(caso_digestivo, intoxicacion_alimentaria, [dolor_abdominal]).
evidencias_de(caso_digestivo, gastritis, [dolor_abdominal]).

evidencias_de(caso_respiratorio, rinitis_alergica, [estornudos, rinorrea_acuosa, prurito_nasal, prurito_ocular, congestion_nasal, lagrimeo]).
evidencias_de(caso_respiratorio, resfriado_comun, [estornudos, rinorrea_acuosa, congestion_nasal]).
evidencias_de(caso_respiratorio, sinusitis, [congestion_nasal]).
evidencias_de(caso_respiratorio, bronquitis, []).

% 11. complicacion_posible(CasoId, Enfermedad, Complicacion)
complicacion_posible(caso_fiebre, dengue, dengue_grave).
complicacion_posible(caso_digestivo, amebiasis, absceso_hepatico_amebiano).
complicacion_posible(caso_respiratorio, rinitis_alergica, sinusitis_secundaria).

% 12. probabilidad(CasoId, Enfermedad, Nivel, Puntaje)
probabilidad(caso_fiebre, dengue, alta, 90).
probabilidad(caso_fiebre, influenza, media, 45).
probabilidad(caso_fiebre, covid19, baja, 25).
probabilidad(caso_fiebre, faringitis_bacteriana, descartada, 0).

probabilidad(caso_digestivo, amebiasis, alta, 88).
probabilidad(caso_digestivo, gastroenteritis_viral, media, 40).
probabilidad(caso_digestivo, gastritis, baja, 20).
probabilidad(caso_digestivo, intoxicacion_alimentaria, descartada, 0).

probabilidad(caso_respiratorio, rinitis_alergica, alta, 92).
probabilidad(caso_respiratorio, resfriado_comun, media, 45).
probabilidad(caso_respiratorio, sinusitis, baja, 20).
probabilidad(caso_respiratorio, bronquitis, descartada, 0).

% 13. diagnostico_mas_probable(CasoId, Enfermedad)
diagnostico_mas_probable(caso_fiebre, dengue).
diagnostico_mas_probable(caso_digestivo, amebiasis).
diagnostico_mas_probable(caso_respiratorio, rinitis_alergica).

% linea_temporal(CasoId, ListaOrdenada)
linea_temporal(caso_fiebre, [fiebre, mialgias, dolor_retroocular, prueba_ns1_positiva]).
linea_temporal(caso_digestivo, [dolor_abdominal, diarrea_con_moco, sangre_en_heces, prueba_copro_ameba]).
linea_temporal(caso_respiratorio, [estornudos, rinorrea_acuosa, prurito_nasal, prurito_ocular, congestion_nasal, lagrimeo, oximetria_normal]).
