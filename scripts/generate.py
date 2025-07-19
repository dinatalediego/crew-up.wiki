import os
from datetime import date, timedelta
from jinja2 import Environment, FileSystemLoader

# Directorios
OUT_DIR = "bitacora"
TEMPLATE_DIR = "templates"

# Contexto de ejemplo (puedes adaptarlo o leerlo de un JSON)
context = {
    "fecha": date.today().isoformat(),
    "avance_general": "70% del MVP completado",
    "desviacion": "+2 días en integración API",
    "log": [
        {"hora": "09:00", "area": "Producto", "actividad": "Sprint review"},
        {"hora": "11:00", "area": "Marketing", "actividad": "Copy campaña"}
    ],
    "bloqueos": ["Falta respuesta de proveedor X", "Recurso QA insuficiente"],
    "proximos": [
        {"responsable": "CTO", "tarea": "Decidir escalado infra", "fecha": (date.today()+timedelta(days=3)).isoformat()}
    ]
}

# Carga y renderizado
env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))
template = env.get_template("bitacora.md.j2")
output = template.render(**context)

# Escritura
os.makedirs(OUT_DIR, exist_ok=True)
filename = os.path.join(OUT_DIR, f"{context['fecha']}.md")
with open(filename, "w", encoding="utf-8") as f:
    f.write(output)
print(f"✅ Generada bitácora: {filename}")
