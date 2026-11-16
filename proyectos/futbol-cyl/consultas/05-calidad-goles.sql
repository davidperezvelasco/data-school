-- Comprobación: ¿de dónde sale la media de goles? Por modalidad y por competición.
with partidos as (
  select ce.modalidad, ce.nombre_publicado, ce.categoria, s.etiqueta temporada,
         m.goles_local, m.goles_visitante
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.season s on s.id = ce.season_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon'
    and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select coalesce(modalidad,'(nulo)') modalidad, count(*) partidos,
       round(avg(goles_local+goles_visitante),2) media_goles,
       round(avg(goles_local),2) media_local, round(avg(goles_visitante),2) media_visitante,
       min(goles_local+goles_visitante) minimo, max(goles_local+goles_visitante) maximo
from partidos group by 1 order by 2 desc;

select nombre_publicado, categoria, count(*) partidos,
       round(avg(goles_local+goles_visitante),2) media
from (select ce.nombre_publicado, ce.categoria, m.goles_local, m.goles_visitante
      from core.match m join core.phase_group pg on pg.id=m.phase_group_id
      join core.competition_edition ce on ce.id=pg.competition_edition_id
      join core.federation f on f.id=ce.federation_id
      where f.codigo='castilla-leon' and m.official_status='played'
        and m.goles_local is not null and m.goles_visitante is not null) x
group by 1,2 order by partidos desc limit 15;
