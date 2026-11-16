-- Goles por tercio de temporada, medido dentro de cada grupo (no por número de jornada,
-- que compara grupos de distinta longitud).
with p as (
  select pg.id grupo, md.numero j, m.goles_local + m.goles_visitante g,
         case when ce.categoria = 'aficionados' then 'aficionados' else 'base' end tramo_grupo
  from core.match m
  join core.phase_group pg on pg.id = m.phase_group_id
  join core.competition_edition ce on ce.id = pg.competition_edition_id
  join core.matchday md on md.id = m.matchday_id
  join core.federation f on f.id = ce.federation_id
  where f.codigo = 'castilla-leon' and m.official_status = 'played'
    and m.goles_local is not null and m.goles_visitante is not null
),
maxj as (select grupo, max(j) tope from p group by 1),
clasif as (
  select p.*, m.tope,
         case when p.j <= m.tope / 3.0 then 'inicio'
              when p.j <= 2 * m.tope / 3.0 then 'medio' else 'final' end tramo
  from p join maxj m on m.grupo = p.grupo
)
select tramo_grupo, tramo, count(*) partidos, round(avg(g), 3) goles_por_partido
from clasif group by 1, 2
order by 1, case tramo when 'inicio' then 1 when 'medio' then 2 else 3 end;
