-- Partidos de un grupo completo para el backtest del modelo (Tercera Federación 2025-26, grupo 43).
with partidos as (
  select md.numero jornada, m.id,
         th.nombre_en_fuente local, ta.nombre_en_fuente visitante,
         m.goles_local gl, m.goles_visitante gv
  from core.match m
  join core.matchday md on md.id = m.matchday_id
  join core.team_entry th on th.id = m.home_team_entry_id
  join core.team_entry ta on ta.id = m.away_team_entry_id
  where m.phase_group_id = 43 and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select jornada, local, visitante, gl, gv from partidos order by jornada, id;
