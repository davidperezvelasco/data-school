---
id: benchmark-de-modelos-locales
titulo: Benchmark de modelos locales
fase: 8
nivel: avanzado
rutas: [ds, de]
prerequisitos: [motores-de-inferencia-para-llms, coste-y-latencia, cuantiles-y-percentiles, bootstrap]
tags: [benchmark, latencia, ttft, percentiles, bootstrap, inferencia]
resumen: Medir un modelo servido en local es un protocolo, no un número: TTFT, tokens por segundo, memoria, percentiles e incertidumbre, con el hardware y el contexto declarados.
fuentes: ["Pope et al. (2023), 'Efficiently Scaling Transformer Inference'", "Kwon et al. (2023), 'Efficient Memory Management for Large Language Model Serving with PagedAttention'", "Efron y Tibshirani (1993), 'An Introduction to the Bootstrap'"]
---

## En una frase

Un benchmark de un modelo local es un **protocolo**: qué hardware, qué cuantización, qué contexto y
qué concurrencia, medido con TTFT, tokens por segundo, memoria y **percentiles**; sin eso, «va a 60
tokens por segundo» no significa nada.

## La idea

«Este modelo va a 60 tokens por segundo» es una frase sin contenido hasta que dice **en qué máquina,
con qué cuantización, con cuántos tokens de contexto y con cuántas peticiones a la vez**. El mismo
modelo de 7.000 millones de parámetros puede ir a 15 o a 80 tokens por segundo según esos cuatro
factores, y la memoria que necesita cambia con el primero y el tercero. Comparar dos modelos sin
declararlos no es un benchmark: es una anécdota.

Hay tres números que no se sustituyen entre sí:

- **TTFT** (*time to first token*): cuánto tarda el usuario en ver la primera palabra. Es lo que
  decide si la aplicación «parece rápida», sobre todo en respuestas cortas.
- **Tokens por segundo** (TPS, o su inverso TPOT): a qué ritmo sale el resto del texto. Es lo que
  decide cuánto tarda una respuesta larga.
- **Memoria**: los pesos ocupan `parámetros × bytes por peso`, y a eso se suma la caché de claves y
  valores, que crece con la longitud del contexto y con las peticiones simultáneas. Si no cabe, no
  hay benchmark: hay swap.

**La media engaña.** Con 20 peticiones, dos de ellas lentas (arranque en frío, una petición que
comparte GPU, una respuesta que se atasca) elevan la media sin describir la experiencia normal. Por
eso se reportan **p50** (la mitad van mejor que eso) y **p95** (el 5 % peor; lo que sufre el usuario
que espera). Un p95 tres veces la media es la señal de que algo pasa en la cola, no en el modelo.

**Un benchmark se repite y se declara.** El protocolo mínimo:

1. declarar hardware (GPU, VRAM), motor de inferencia y versión, cuantización y contexto;
2. calentar el modelo (la primera petición carga pesos y compila kernels, y no se mide);
3. fijar el conjunto de prompts y el número de tokens de salida (si no, se comparan longitudes);
4. medir varias veces por configuración y reportar p50, p95 y el número de muestras;
5. dar la **incertidumbre**: con pocas muestras, un intervalo por bootstrap o por rango;
6. repetir en la otra máquina con el mismo protocolo, o no comparar.

Y una advertencia que ahorra discusiones: el **throughput agregado** (tokens por segundo sumando
peticiones concurrentes) no es la latencia de una petición. Un servidor con `batch` grande puede
subir el total y bajar la experiencia individual; las dos cifras miden cosas distintas.

## Definición formal

Para una petición `i`, con `t_peticion` el instante en que sale, `t_primer` el del primer token y
`t_ultimo` el del último:

:::formula
TTFT_i = t_primer(i) − t_peticion(i)        TPS_i = tokens_i / (t_ultimo(i) − t_primer(i))
:::

:::parametros
| Símbolo | Qué es | Unidades | Si sube… |
| --- | --- | --- | --- |
| `TTFT` | Tiempo hasta el primer token | segundos | Sube con el contexto de entrada y con la cola de peticiones; es la latencia que percibe el usuario |
| `TPS` | Tokens generados por segundo, sin contar el TTFT | tokens/s | Sube con cuantizaciones más agresivas y baja al crecer la longitud de salida o la concurrencia |
| `TPOT` | Tiempo por token de salida: `(t_ultimo − t_primer) / (tokens − 1)` | segundos/token | Es el inverso del TPS; útil cuando se compara con la latencia de red |
| `p50`, `p95` | Percentiles de una métrica sobre las muestras | las de la métrica | El p95 describe la cola: dos peticiones lentas de veinte no mueven la media y sí el p95 |
| `parámetros × bytes` | Tamaño de los pesos | GB | `fp16` = 2 bytes por peso, `int8` = 1, `int4` = 0,5. Es el suelo de memoria, no el total: falta la caché KV |
| `B` | Número de remuestreos del bootstrap | réplicas | Más `B` estabiliza el intervalo; con 1.000–10.000 es suficiente para reportar |
:::

El intervalo de confianza del percentil se estima **remuestreando** las medidas con reemplazo y
mirando los percentiles 2,5 y 97,5 de la distribución de remuestreos:

:::formula
IC 95 % de p95 = [percentil 2,5 %; percentil 97,5 %] de { p95(muestra_b) : b = 1…B }
:::

- El bootstrap no inventa información: si las 20 muestras no incluyen la cola real, el intervalo
  saldrá estrecho y equivocado. Sirve para no confundir 20 medidas con una certeza.
- Dos configuraciones son distintas cuando sus intervalos no se solapan; si se solapan, la diferencia
  observada puede ser ruido de muestreo y hay que medir más.

## Ejemplo

Veinte peticiones medidas en una misma máquina, con el modelo caliente y un prompt fijo:

| Métrica | Valor |
| --- | ---: |
| TTFT media | 0,584 s |
| TTFT p50 | 0,485 s |
| TTFT p95 | 1,364 s |
| TTFT máximo | 1,620 s |
| Tokens/s media | 66,2 |
| Tokens/s p50 | 67,0 |
| Tokens/s mínimo | 57,7 |
| Pesos en `fp16` / `int8` / `int4` | 14,0 / 7,0 / 3,5 GB |

La media del TTFT (0,584 s) no describe una petición normal: el p50 es 0,485 s y el p95, 1,364 s.
Solo 2 de 20 peticiones superan 1 segundo, y son las que destrozan la experiencia percibida. Si
reportas la media, el resumen «0,58 s» esconde que una de cada veinte espera más del doble.

La incertidumbre, con 10.000 remuestreos y semilla fija:

| Estadístico | Puntual | IC 95 % bootstrap | Ancho |
| --- | ---: | ---: | ---: |
| p95 del TTFT | 1,364 s | [0,571; 1,620] s | 1.050 ms |
| media del TTFT | 0,584 s | [0,471; 0,735] s | 264 ms |

Con 20 muestras, el p95 casi no está medido: su intervalo va de 0,57 a 1,62 s porque la cola depende
de dos observaciones. La media está mucho mejor acotada y por eso **parece** más fiable, aunque no
describa al usuario que espera. Para reportar un p95 serio hacen falta más de 100 peticiones o un
protocolo que provoque la cola a propósito.

## Código

Primer bloque: a partir de 20 medidas, el resumen que importa —media, p50, p95, tokens por segundo y
memoria de los pesos— sin depender de ninguna librería externa al ecosistema de datos.

```python verificable
import numpy as np

# 20 peticiones medidas en la misma maquina. ttft = instante del primer token y fin = instante del
# ultimo, en segundos; tokens = tokens generados en esa peticion.
ttft = np.array([0.42, 0.51, 0.38, 0.47, 0.55, 0.43, 0.62, 0.48, 1.35, 0.44,
                 0.52, 0.40, 0.58, 0.46, 0.49, 0.53, 0.41, 0.57, 0.45, 1.62])
fin = np.array([3.10, 2.60, 2.20, 2.90, 3.40, 2.70, 3.80, 3.00, 6.90, 2.80,
                3.20, 2.40, 3.60, 2.90, 3.10, 3.30, 2.50, 3.70, 2.80, 7.40])
tokens = np.array([180, 140, 120, 160, 200, 150, 210, 170, 320, 155,
                   185, 130, 205, 165, 175, 190, 135, 215, 160, 340])

tps = tokens / (fin - ttft)
print(f"peticiones: {ttft.size}")
print(f"TTFT media {ttft.mean():.3f} s · p50 {np.percentile(ttft, 50):.3f} s · p95 {np.percentile(ttft, 95):.3f} s · max {ttft.max():.3f} s")
print(f"tokens/s media {tps.mean():.1f} · p50 {np.percentile(tps, 50):.1f} · min {tps.min():.1f}")

# Memoria de los pesos: parametros x bytes por peso. El KV cache va aparte y crece con el contexto.
parametros = 7e9
print()
for nombre, bytes_peso in [("fp16", 2), ("int8", 1), ("int4", 0.5)]:
    print(f"pesos {nombre}: {parametros * bytes_peso / 1e9:.1f} GB")

# Con la media no se ve la cola: 2 de 20 peticiones se llevan el p95.
print()
print("peticiones por encima de 1 s:", int((ttft > 1.0).sum()), "de", ttft.size)
```

:::claves
- `tokens / (fin - ttft)` divide arrays elemento a elemento: es el TPS de **cada** petición, sin incluir la espera hasta el primer token. Si dividieras entre `fin`, mezclarías latencia de arranque y velocidad de generación.
- `np.percentile(ttft, 95)` interpola entre muestras; con 20 valores, el p95 cae entre la segunda y la tercera más lentas. Es una estimación, no una medida: por eso el segundo bloque pone intervalo.
- `ttft > 1.0` devuelve un array de booleanos y `.sum()` cuenta los `True`, porque valen 1. Es la forma barata de ver cuántas peticiones se van de la experiencia normal.
- La memoria se calcula con **bytes por peso**, no con el tamaño del fichero descargado: un modelo de 7.000 millones en `fp16` ocupa 14 GB solo en pesos, más caché KV y activaciones. La VRAM necesaria es siempre mayor que esa cifra.
- `np.float64` se imprime con `:.3f` sin problema, pero si el número viaja a un JSON hay que convertirlo con `float(...)` primero; aquí solo se imprime.
:::

Segundo bloque: la incertidumbre del p95 y de la media por bootstrap, con semilla fija para que el
resultado se pueda repetir.

```python verificable
import numpy as np

ttft = np.array([0.42, 0.51, 0.38, 0.47, 0.55, 0.43, 0.62, 0.48, 1.35, 0.44,
                 0.52, 0.40, 0.58, 0.46, 0.49, 0.53, 0.41, 0.57, 0.45, 1.62])

rng = np.random.default_rng(2026)
n = ttft.size
p95_boot = np.empty(10000)
media_boot = np.empty(10000)
for i in range(10000):
    muestra = rng.choice(ttft, size=n, replace=True)  # remuestreo con reemplazo
    p95_boot[i] = np.percentile(muestra, 95)
    media_boot[i] = muestra.mean()

p95 = np.percentile(ttft, 95)
lo, hi = np.percentile(p95_boot, [2.5, 97.5])
media = ttft.mean()
lo_m, hi_m = np.percentile(media_boot, [2.5, 97.5])
print(f"p95 puntual: {p95:.3f} s · IC 95% bootstrap: [{lo:.3f}, {hi:.3f}] s · ancho {(hi - lo) * 1000:.0f} ms")
print(f"media puntual: {media:.3f} s · IC 95% bootstrap: [{lo_m:.3f}, {hi_m:.3f}] s · ancho {(hi_m - lo_m) * 1000:.0f} ms")
print(f"replicas: {p95_boot.size} · semilla fija para que el resultado se repita")
```

:::claves
- `rng.choice(ttft, size=n, replace=True)` es el corazón del bootstrap: se toman `n` valores **con reemplazo** del propio conjunto. Cada remuestreo es un mundo posible con las mismas 20 medidas; la dispersión entre mundos es la incertidumbre.
- La semilla `2026` fija la secuencia aleatoria: el benchmark se repite con los mismos números. Sin semilla, el intervalo cambiaría en cada ejecución y no podrías comparar dos informes.
- `np.empty(10000)` reserva memoria sin inicializar; se rellena entero en el bucle, así que da igual que el contenido inicial sea basura. Con `np.append` dentro del bucle el código sería cuadrático y no escalaría.
- `np.percentile(x, [2.5, 97.5])` devuelve **dos** valores a la vez y se desempaqueta en `lo, hi`. El intervalo del p95 es enorme (1.050 ms) frente al de la media (264 ms): con pocas muestras, la cola es lo último que se estabiliza.
- Un intervalo estrecho no garantiza una medición buena: si el protocolo no provocó la cola real (concurrencia, contextos largos), el bootstrap será preciso midiendo una situación que no es la de producción.
:::

## Errores típicos

- **Reportar la media sin percentiles.** La media del ejemplo (0,584 s) no dice que una de cada veinte
  peticiones espera 1,6 s. La experiencia del usuario vive en la cola; si no la mides, no la ves.
- **No declarar el hardware y la configuración.** GPU, VRAM, motor, versión, cuantización, contexto y
  concurrencia son parte del resultado. Sin ellos, el número no se puede comparar con ningún otro
  ([[motores-de-inferencia-para-llms|motores de inferencia]]).
- **Comparar dos modelos con distintas longitudes de salida.** Si un modelo genera 300 tokens y el
  otro 120, comparar tiempos totales mide el prompt, no el modelo. Fija tokens de salida o compara
  TPS y TPOT.
- **Medir en frío.** La primera petición carga los pesos, compila kernels y reserva memoria: puede
  tardar varias veces más. Se descarta (calentamiento) y se dice en el informe.
- **Medir con concurrencia 1 y extrapolar a producción.** Con una sola petición, el TPS es el mejor
  posible; con diez a la vez, el throughput sube y la latencia por petición empeora. Mide las dos si
  el servicio va a recibir concurrencia.
- **Confundir GB de pesos con VRAM necesaria.** Los pesos son el suelo; la caché KV crece con el
  contexto y con las peticiones simultáneas, y puede duplicar la memoria necesaria
  ([[ventanas-de-contexto|ventana de contexto]]).
- **20 muestras y una conclusión.** Con pocas medidas, la diferencia que parece clara puede ser ruido;
  el intervalo del p95 lo enseña. Más muestras y más repeticiones antes de declarar un ganador
  ([[bootstrap|bootstrap]]).
- **Mezclar throughput agregado con latencia individual.** «Tokens por segundo» puede significar dos
  cosas distintas según se sumen peticiones o no; di siempre cuál.

## Comprueba que lo sabes

:::quiz
p: Dos máquinas miden el mismo modelo: una da 60 tokens/s y otra 30 tokens/s. ¿Qué falta para poder concluir algo?
o: Nada: la primera es el doble de rápida
o: Declarar la cuantización, el contexto y la concurrencia de cada medida; sin eso los números no son comparables
o: Medir más tokens de salida en la segunda, para igualar el tiempo
a: 2
e: El TPS depende de la cuantización, de la longitud del contexto, de la concurrencia y del motor. Un `int4` en un portátil no compite con un `fp16` en una GPU, y comparar sin declararlo es comparar configuraciones a ciegas.
:::

:::quiz
p: En 20 peticiones, la media del TTFT es 0,584 s y el p95 es 1,364 s. ¿Qué historia cuentan esos dos números?
o: Que la media y el p95 miden lo mismo y uno está mal
o: Que la mitad de las peticiones van por debajo de ~0,49 s, pero una de cada veinte se va a más de 1,36 s: hay cola que la media esconde
o: Que el sistema es lento porque el p95 es el doble de la media
a: 2
e: La media se queda en medio de la distribución y no describe la cola. El p50 (0,485 s) es la petición normal y el p95 (1,364 s) es el usuario que sufre. Reportar solo la media oculta justo lo que hay que arreglar.
:::

:::quiz
p: ¿Para qué sirve el bootstrap en este benchmark?
o: Para generar más peticiones sintéticas y subir la muestra
o: Para estimar cuánto puede variar el estadístico (p95, media) al repetir la medición, remuestreando las medidas existentes
o: Para eliminar los valores atípicos de la muestra
a: 2
e: El bootstrap no crea información nueva: remuestrea con reemplazo las medidas que ya tienes para estimar la variabilidad del estadístico. Con 20 muestras, el intervalo del p95 sale enorme y avisa de que ese número no está medido.
:::

:::aviso
Un benchmark sin protocolo escrito no se puede repetir y, por tanto, no se puede creer. Antes de
comparar dos modelos, escribe hardware, motor, cuantización, contexto, número de peticiones,
tokens de salida y si hay concurrencia; guarda las medidas crudas y el script. El informe que no
permite repetir la medición es una anécdota con formato de tabla.
:::
