# Verificador de los 4 datasets nuevos del lote 2026-11-05 (task-1).
# Uso: powershell.exe -NoProfile -ExecutionPolicy Bypass -File datasets\_verificar-nuevos.ps1
# Comprueba el manifiesto nuevo, los 4 CSV, las 4 fichas, VERIFICACION-NUEVOS, los enlaces
# y que los ficheros protegidos del manifiesto principal sigan intactos.
# Exit 0 solo si TODO pasa; imprime el recuento de criterios.
# ASCII puro a proposito; los .md se leen con -Encoding UTF8 (Windows PowerShell 5.1 los lee ANSI si no).

$ErrorActionPreference = 'Stop'
$datasets = $PSScriptRoot
$fallos = New-Object System.Collections.ArrayList
$script:total = 0

$iAcento = [char]0x00ED   # i con tilde
$nTilde  = [char]0x00F1   # n con tilde
$bt      = [char]0x60     # acento grave de markdown

function Ok($cond, $msg) {
  $script:total++
  if ($cond) { "  OK    $msg" } else { "  FALLO $msg"; [void]$fallos.Add($msg) }
}
function Leer($ruta) { Get-Content $ruta -Raw -Encoding UTF8 }

$nuevos = @('precios-empresa', 'fundamentales-empresa', 'credito-empresas', 'frenadas-f1')
$esperado = @{
  'precios-empresa'       = @{ filas = 4000; cols = 8 }
  'fundamentales-empresa' = @{ filas = 50;   cols = 16 }
  'credito-empresas'      = @{ filas = 300;  cols = 8 }
  'frenadas-f1'           = @{ filas = 1200; cols = 8 }
}
$manifiestoNuevo = Join-Path $datasets 'datasets-nuevos-2026-11-05.json'
$fichasNuevas    = Join-Path $datasets 'FICHAS-NUEVOS-2026-11-05.md'
$verifNuevos     = Join-Path $datasets 'VERIFICACION-NUEVOS-2026-11-05.md'

"== 0. Ficheros del manifiesto principal intactos =="
$protegidos = @{
  'datasets.json'            = 'e25351858ef11b3a5e087adb660b3fbc60cf209f0e707e689301db0a9cee222d'
  'FICHAS.md'                = '132eff1520524fdea72b4e11155848030e67a7084ad9eb48a08713ce338f430a'
  'VERIFICACION.md'          = '61baeafa837181c6f5faa56ed717e8de6692d0f191ae791255ab30033e4d1ad3'
  '_verificar-fichas.ps1'    = '4d78f06d97c3b47d12465653d00bbcc88878cadf777519b0a904e70219b2a225'
  'generar-datasets.mjs'     = 'e5db486b1318828ddd155cd2516b75b01513969776b88daabea56b8a1f583355'
}
foreach ($k in $protegidos.Keys) {
  $ruta = Join-Path $datasets $k
  if (-not (Test-Path $ruta)) { Ok $false "$k existe (no se encuentra)"; continue }
  $h = (Get-FileHash $ruta -Algorithm SHA256).Hash.ToLower()
  Ok ($h -eq $protegidos[$k]) "$k intacto (sha256 $h)"
}

"== 1. datasets-nuevos-2026-11-05.json =="
$mOk = Test-Path $manifiestoNuevo
Ok $mOk 'el manifiesto nuevo existe'
$m = $null
if ($mOk) {
  try { $m = Leer $manifiestoNuevo | ConvertFrom-Json } catch { Ok $false "el manifiesto nuevo no es JSON valido: $($_.Exception.Message)" }
}
if ($m -ne $null) {
  Ok ($m.version -eq 1) 'manifiesto nuevo: version 1'
  Ok ([string]$m.generadoPor -match 'generar-datasets\.mjs') 'manifiesto nuevo: generadoPor cita generar-datasets.mjs'
  Ok ([string]$m.semilla -match 'fija') 'manifiesto nuevo: semilla fija declarada'
  Ok ([string]$m.licencia -match 'CC0-1\.0') 'manifiesto nuevo: licencia CC0-1.0'
  $conjuntos = @($m.conjuntos)
  Ok ($conjuntos.Count -eq 4) "manifiesto nuevo: 4 conjuntos (encontrados $($conjuntos.Count))"
  $ids = @($conjuntos | ForEach-Object { $_.id })
  $faltanIds = @($nuevos | Where-Object { $ids -notcontains $_ })
  Ok ($faltanIds.Count -eq 0) "manifiesto nuevo: los 4 ids esperados (faltan: $($faltanIds -join ', '))"
  foreach ($s in $conjuntos) {
    $camposOk = (@('id','titulo','fichero','filas','columnas','descripcion','origen','licencia','checksum') | Where-Object { $s.PSObject.Properties.Name -notcontains $_ })
    Ok ($camposOk.Count -eq 0) "conjunto '$($s.id)': tiene los 9 campos del manifiesto (faltan: $($camposOk -join ', '))"
    Ok ([string]$s.origen -eq 'sintetico') "conjunto '$($s.id)': origen sintetico"
    Ok ([string]$s.licencia -eq 'CC0-1.0') "conjunto '$($s.id)': licencia CC0-1.0"
    Ok ([string]$s.checksum -match '^sha256:[0-9a-f]{64}$') "conjunto '$($s.id)': checksum con formato sha256:<64 hex>"
    Ok ($s.columnas -is [array] -and @($s.columnas).Count -gt 0) "conjunto '$($s.id)': columnas como lista no vacia"
    $colsSinTipo = @($s.columnas | Where-Object { -not $_.nombre -or -not $_.tipo })
    Ok ($colsSinTipo.Count -eq 0) "conjunto '$($s.id)': cada columna tiene nombre y tipo"
    if ($esperado.ContainsKey($s.id)) {
      Ok ([int]$s.filas -eq $esperado[$s.id].filas) "conjunto '$($s.id)': filas declaradas = $($esperado[$s.id].filas) (manifiesto: $($s.filas))"
      Ok (@($s.columnas).Count -eq $esperado[$s.id].cols) "conjunto '$($s.id)': columnas declaradas = $($esperado[$s.id].cols) (manifiesto: $(@($s.columnas).Count))"
    }
  }
}

"== 2. Los 4 CSV y sus sha256 =="
foreach ($id in $nuevos) {
  $csv = Join-Path $datasets ("csv/" + $id + '.csv')
  $existe = Test-Path $csv
  Ok $existe "csv/$id.csv existe"
  if (-not $existe) { continue }
  $s = $null
  if ($m -ne $null) { $s = @($m.conjuntos | Where-Object { $_.id -eq $id })[0] }
  if ($s -eq $null) { Ok $false "csv/$id.csv: no hay entrada en el manifiesto nuevo para comparar"; continue }
  $h = 'sha256:' + (Get-FileHash $csv -Algorithm SHA256).Hash.ToLower()
  Ok ($h -eq $s.checksum) "csv/$id.csv: sha256 del fichero = manifiesto ($h)"
  $lineas = @(Get-Content $csv)
  $hdr = $lineas[0]
  $cols = $hdr -split ','
  $esperadas = @($s.columnas | ForEach-Object { $_.nombre })
  Ok (($cols -join ',') -eq ($esperadas -join ',')) "csv/$id.csv: cabecera = nombres y orden del manifiesto"
  Ok (-not ($hdr -match '"') -and @($cols | Where-Object { $_ -eq '' }).Count -eq 0) "csv/$id.csv: cabecera sin comillas ni campos vacios"
  Ok ($cols.Count -eq @($s.columnas).Count) "csv/$id.csv: la cabecera tiene $(@($s.columnas).Count) columnas (tiene $($cols.Count))"
  $filasReales = $lineas.Count - 1
  Ok ($filasReales -eq [int]$s.filas) "csv/$id.csv: filas de datos = declaradas ($filasReales / $($s.filas))"
}

"== 3. FICHAS-NUEVOS-2026-11-05.md =="
$fOk = Test-Path $fichasNuevas
Ok $fOk 'FICHAS-NUEVOS-2026-11-05.md existe'
if ($fOk) {
  $f = Leer $fichasNuevas
  Ok (([regex]::Matches($f, '(?m)^### \d+\. ')).Count -eq 4) "4 secciones ### (una por ficha), encontradas $(([regex]::Matches($f, '(?m)^### \d+\. ')).Count)"
  Ok (([regex]::Matches($f, '(?m)^- \*\*id\*\*:')).Count -eq 4) "4 campos id"
  $campos = @('id', ('t' + $iAcento + 'tulo'), 'fichero', 'licencia', 'procedencia',
              ('tama' + $nTilde + 'o'), 'columnas y tipos', 'checksum', 'dificultad',
              'preguntas que permite responder', 'proyectos que lo usan', 'limitaciones')
  foreach ($c in $campos) {
    $pat = '(?m)^- \*\*' + [regex]::Escape($c) + '\*\*:'
    $n = [regex]::Matches($f, $pat).Count
    Ok ($n -eq 4) "campo '$c' en las 4 fichas (encontrado $n)"
  }
  $bloques = [regex]::Split($f, '(?m)^### \d+\. ') | Select-Object -Skip 1
  Ok ($bloques.Count -eq 4) "documento dividido en 4 bloques ($($bloques.Count))"
  $secuencias = @{}
  foreach ($b in $bloques) {
    $k = (@([regex]::Matches($b, '(?m)^- \*\*([^*]+)\*\*:') | ForEach-Object { $_.Groups[1].Value }) -join '|')
    if (-not $secuencias.ContainsKey($k)) { $secuencias[$k] = 0 }
    $secuencias[$k]++
  }
  Ok ($secuencias.Count -eq 1) "secuencia de los 12 campos identica en las 4 fichas ($($secuencias.Count) variante/s)"
  $proyectosMapa = @{
    'precios-empresa'       = @('P49', 'P56')
    'fundamentales-empresa' = @('P50', 'P51')
    'credito-empresas'      = @('P52')
    'frenadas-f1'           = @('P62')
  }
  foreach ($b in $bloques) {
    $idm = [regex]::Match($b, '`([a-z0-9\-]+)`')
    if (-not $idm.Success) { Ok $false 'ficha sin id reconocible'; continue }
    $id = $idm.Groups[1].Value
    Ok ($nuevos -contains $id) "ficha con id del lote: '$id'"
    Ok ($b -match 'CC0-1\.0') "ficha '$id': licencia CC0-1.0"
    Ok ($b -match 'generar-datasets\.mjs') "ficha '$id': procedencia cita generar-datasets.mjs"
    if ($esperado.ContainsKey($id)) {
      $tam = '(' + $esperado[$id].filas + ' filas . ' + $esperado[$id].cols + ' columnas)'
      Ok ($b -match $tam) "ficha '$id': tamano $($esperado[$id].filas) filas x $($esperado[$id].cols) columnas"
    }
    if ($m -ne $null) {
      $s = @($m.conjuntos | Where-Object { $_.id -eq $id })[0]
      if ($s -ne $null) {
        Ok ($b.Contains([string]$s.checksum)) "ficha '$id': cita el checksum del manifiesto"
        Ok ($b -match ('csv/' + [regex]::Escape($id) + '\.csv')) "ficha '$id': enlaza csv/$id.csv"
      }
    }
    # Solo las preguntas: las lineas de proyecto empiezan por acento grave.
    $preg = @([regex]::Matches($b, '(?m)^  - [^`]') | ForEach-Object { $_.Value })
    Ok ($preg.Count -ge 3 -and $preg.Count -le 5) "ficha '$id': 3-5 preguntas ($($preg.Count))"
    if ($proyectosMapa.ContainsKey($id)) {
      $faltanProy = @($proyectosMapa[$id] | Where-Object { $b -notmatch $_ })
      Ok ($faltanProy.Count -eq 0) "ficha '$id': cita los proyectos del encargo (faltan: $($faltanProy -join ', '))"
    }
    Ok ($b -match 'limitaciones') "ficha '$id': campo limitaciones en el bloque"
  }
}

"== 4. VERIFICACION-NUEVOS-2026-11-05.md =="
$vOk = Test-Path $verifNuevos
Ok $vOk 'VERIFICACION-NUEVOS-2026-11-05.md existe'
if ($vOk) {
  $v = Leer $verifNuevos
  Ok ($v -match 'data_profile') 'cita la herramienta data_profile'
  Ok ($v -match '2026-11-05') 'fecha 2026-11-05'
  Ok (([regex]::Matches($v, '(?m)^### \d+\. `')).Count -eq 4) "4 perfiles con seccion propia (encontrados $(([regex]::Matches($v, '(?m)^### \d+\. `')).Count))"
  Ok (([regex]::Matches($v, '(?m)^\| \d+ \| `')).Count -eq 4) 'tabla resumen con 4 filas de dataset'
  Ok ($v -match '4/4') 'resultado global 4/4'
  Ok ($v -match 'datasets-nuevos-2026-11-05\.json') 'cita el manifiesto nuevo'
  foreach ($id in $nuevos) {
    Ok ($v -match [regex]::Escape($id)) "nombra el dataset '$id'"
  }
}

"== 5. Ediciones minimas de README.md y CATALOGO.md =="
$r = Leer (Join-Path $datasets 'README.md')
Ok (($r -match '(?m)^## Datasets nuevos del lote 2026-11-05')) 'README: seccion nueva al final'
Ok (($r -match '\]\(FICHAS-NUEVOS-2026-11-05\.md\)')) 'README enlaza FICHAS-NUEVOS-2026-11-05.md'
Ok (($r -match '\]\(VERIFICACION-NUEVOS-2026-11-05\.md\)')) 'README enlaza VERIFICACION-NUEVOS-2026-11-05.md'
Ok (($r -match '\]\(datasets-nuevos-2026-11-05\.json\)')) 'README enlaza datasets-nuevos-2026-11-05.json'
Ok (($r -match '\]\(_verificar-nuevos\.ps1\)')) 'README enlaza _verificar-nuevos.ps1'
Ok (($r -match 'manifiesto principal') -and ($r -match '10')) 'README deja claro que el manifiesto principal sigue en 10'
$c = Leer (Join-Path $datasets 'CATALOGO.md')
Ok (($c -match '(?m)^## Datasets nuevos del lote 2026-11-05')) 'CATALOGO: seccion adicional al final'
foreach ($id in $nuevos) { Ok ($c -match [regex]::Escape($id)) "CATALOGO: nombra el dataset '$id'" }

"== 6. Enlaces relativos y marcadores de los .md nuevos =="
foreach ($doc in @($fichasNuevas, $verifNuevos)) {
  if (-not (Test-Path $doc)) { Ok $false "$(Split-Path -Leaf $doc): no existe, no se pueden comprobar enlaces"; continue }
  $nombre = Split-Path -Leaf $doc
  $texto = Leer $doc
  $enlaces = [regex]::Matches($texto, '\]\(([^)#\s]+)') | ForEach-Object { $_.Groups[1].Value }
  $rotos = @()
  foreach ($e in $enlaces) {
    if ($e -match '^(https?:|mailto:)') { continue }
    if (-not (Test-Path (Join-Path $datasets $e))) { $rotos += $e }
  }
  Ok ($rotos.Count -eq 0) "${nombre}: enlaces relativos correctos (rotos: $($rotos -join ', '))"
  # -cmatch: solo mayusculas. En castellano "todo" es una palabra normal y -match no distingue caja.
  Ok (-not ($texto -cmatch '\b(TODO|PENDIENTE|FIXME|XXX)\b')) "${nombre}: sin marcadores pendientes"
}

""
"criterios ejecutados: $script:total"
if ($fallos.Count -eq 0) { "RESULTADO: VERDE - todos los criterios pasan"; exit 0 }
"RESULTADO: ROJO - $($fallos.Count) criterio(s) sin cumplir:"
$fallos | ForEach-Object { "  - $_" }
exit 1
