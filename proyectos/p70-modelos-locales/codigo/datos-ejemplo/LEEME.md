# Datos de ejemplo (P70)

- `modelo-ficha.json`: captura **real** del catálogo de Hugging Face Hub, consultada el
  2026-11-06 en <https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct>.
  Se guardan solo los campos que usa el proyecto (licencia, `gated`, idioma y parámetros).
- `medidas-remoto.json`: latencias de **ejemplo**, inventadas para que `comparar.py` funcione
  sin red ni clave. No son medidas de un proveedor real y no deben citarse como resultado.

Para la fuente real:

```powershell
# Ficha del modelo (sin clave para el catálogo público)
curl.exe -s "https://huggingface.co/api/models/HuggingFaceTB/SmolLM2-135M-Instruct"

# Mediciones reales en local (requiere Ollama con el modelo descargado)
python medir.py --ollama
```
