-- Fútbol · balance por equipo y temporada (solo partidos jugados con resultado).
-- Una fila por equipo-temporada-edición: partidos, goles a favor, en contra y puntos.
with partidos as (
  select m.id, m.goles_local, m.goles_visitante,
         m.home_team_entry_id, m.away_team_entry_id,
         ce.id ce_id, ce.nombre_publicado, ce.categoria, pg.nombre grupo,
         pg.id grupo_id, coalesce(ce.modalidad,'desconocida') modalidad,
         coalesce(ce.genero,'desconocido') genero,
         s.etiqueta temporada, s.orden
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
),
lados as (
  select id, ce_id, nombre_publicado, categoria, grupo, grupo_id, modalidad, genero, temporada, orden,
         home_team_entry_id equipo, goles_local gf, goles_visitante ga,
         case when goles_local > goles_visitante then 3
              when goles_local = goles_visitante then 1 else 0 end puntos
  from partidos
  union all
  select id, ce_id, nombre_publicado, categoria, grupo, grupo_id, modalidad, genero, temporada, orden,
         away_team_entry_id equipo, goles_visitante gf, goles_local ga,
         case when goles_visitante > goles_local then 3
              when goles_visitante = goles_local then 1 else 0 end puntos
  from partidos
)
select l.orden, l.temporada, l.modalidad, l.genero, l.categoria, l.grupo_id, l.grupo,
       l.nombre_publicado, te.nombre_en_fuente equipo, ts.nombre equipo_temporada, ts.club_id,
       count(*) partidos, sum(l.gf) gf, sum(l.ga) ga, sum(l.puntos) puntos
from lados l
join core.team_entry te on te.id = l.equipo
join core.team_season ts on ts.id = te.team_season_id
group by 1,2,3,4,5,6,7,8,9,10,11
having count(*) >= 10
order by l.orden, puntos desc;
