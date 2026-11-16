-- Totales del conjunto: partidos, goles y reparto local/empate/visitante.
with p as (
  select coalesce(ce.modalidad,'desconocida') modalidad, coalesce(ce.genero,'desconocido') genero,
         m.goles_local gl, m.goles_visitante gv
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo='castilla-leon' and m.official_status='played'
    and m.goles_local is not null and m.goles_visitante is not null
)
select 'TOTAL' grupo, count(*) partidos, sum(gl) goles_local, sum(gv) goles_visitante,
       sum(gl+gv) goles, round(avg(gl+gv),3) media,
       round(100.0*count(*) filter (where gl>gv)/count(*),1) pct_local,
       round(100.0*count(*) filter (where gl=gv)/count(*),1) pct_empate,
       round(100.0*count(*) filter (where gl<gv)/count(*),1) pct_visitante,
       round(avg(gl),3) media_local, round(avg(gv),3) media_visitante
from p
union all
select modalidad, count(*), sum(gl), sum(gv), sum(gl+gv), round(avg(gl+gv),3),
       round(100.0*count(*) filter (where gl>gv)/count(*),1),
       round(100.0*count(*) filter (where gl=gv)/count(*),1),
       round(100.0*count(*) filter (where gl<gv)/count(*),1),
       round(avg(gl),3), round(avg(gv),3)
from p group by 1 order by 1;
