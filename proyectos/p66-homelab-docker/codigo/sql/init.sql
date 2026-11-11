-- Paso 3 · Siembra la base con tres filas de ejemplo.
-- Por qué: un stack recién levantado tiene que enseñar algo sin cargar datos a mano.
-- Salida esperada: "INSERT 0 3" en el log de postgres la primera vez.
-- Si falla: "relation tablon already exists" → el volumen no está vacío; baja con `docker compose down -v`.
-- Inicialización de la base: una tabla y tres filas de ejemplo.
-- Va montado en /docker-entrypoint-initdb.d/, así que solo se ejecuta con el volumen vacío.
CREATE TABLE IF NOT EXISTS tablon (
    id      SERIAL PRIMARY KEY,
    texto   TEXT NOT NULL,
    creado  TIMESTAMPTZ NOT NULL DEFAULT now()
);

INSERT INTO tablon (texto) VALUES
    ('primer aviso del homelab'),
    ('segundo aviso: la copia se prueba'),
    ('tercer aviso: el proxy ya tiene TLS');
