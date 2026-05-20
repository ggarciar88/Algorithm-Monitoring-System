# Algorithm Monitoring System

Proyecto orientado a monitorización de calidad algorítmica.

## Qué hace
- Simula outputs de modelos/rutas
- Detecta drift
- Genera alertas
- Calcula métricas de calidad
- Guarda logs

## Cómo ejecutar

```bash
pip install -r requirements.txt
python src/simulate_stream.py
python src/monitor.py
```