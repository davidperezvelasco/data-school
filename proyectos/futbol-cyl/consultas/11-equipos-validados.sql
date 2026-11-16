-- Fútbol · equipos cuyo cómputo desde los resultados cuadra con la clasificación oficial.
-- Solo estos entran en el ranking de «rinde por encima de lo esperado»: si un equipo suma
-- partidos de otra fase o le falta una jornada, su balance no es comparable y se aparta.
with ultima as (
  select phase_group_id, max(matchday_id) md from core.standing_snapshot group by 1
),
oficial as (
  select s.phase_group_id, s.team_entry_id, s.puntos, s.jugados, s.goles_favor, s.goles_contra
  from core.standing_snapshot s
  join ultima u on u.phase_group_id = s.phase_group_id and u.md = s.matchday_id
),
calculado as (
  select x.phase_group_id, x.equipo team_entry_id, count(*) jugados,
         sum(x.gf) gf, sum(x.ga) ga, sum(x.puntos) puntos
  from (
    select m.id, m.phase_group_id, m.home_team_entry_id equipo, m.goles_local gf, m.goles_visitante ga,
           case when m.goles_local>m.goles_visitante then 3 when m.goles_local=m.goles_visitante then 1 else 0 end puntos
    from core.match m where m.official_status='played' and m.goles_local is not null
    union all
    select m.id, m.phase_group_id, m.away_team_entry_id, m.goles_visitante, m.goles_local,
           case when m.goles_visitante>m.goles_local then 3 when m.goles_local=m.goles_visitante then 1 else 0 end
    from core.match m where m.official_status='played' and m.goles_local is not null
  ) x
  join core.phase_group pg on pg.id = x.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
  group by 1, 2
)
select se.etiqueta temporada, ce.categoria, ce.nombre_publicado, pg.id grupo_id, pg.nombre grupo,
       te.nombre_en_fuente equipo, ts.nombre equipo_temporada, ts.club_id,
       c.jugados partidos, c.gf, c.ga, c.puntos,
       o.jugados oficial_jugados, o.puntos oficial_puntos, o.goles_favor oficial_gf, o.goles_contra oficial_ga,
       (o.jugados = c.jugados and o.puntos = c.puntos
        and o.goles_favor = c.gf and o.goles_contra = c.ga) cuadra
from calculado c
join oficial o on o.phase_group_id = c.phase_group_id and o.team_entry_id = c.team_entry_id
join core.phase_group pg on pg.id = c.phase_group_id
join core.competition_edition ce on ce.id = pg.competition_edition_id
join core.season se on se.id = ce.season_id
join core.team_entry te on te.id = c.team_entry_id
join core.team_season ts on ts.id = te.team_season_id
order by se.orden, ce.categoria, c.puntos desc;
