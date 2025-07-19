# …ya tienes env y FileSystemLoader configurados…
template = env.get_template("monthly_review.md.j2")

context = {
    "mes_nombre": "Julio",
    "año": "2025",
    "fecha": date.today().isoformat(),
    "asistentes": ["CEO", "COO", "CFO", "CPO"],
    "responsable": "Gerente de Operaciones",
    "lanzamiento": {
        "fase": "MVP completado",
        "hitos": ["Onboarding listo", "API integrada", "Testing QA"],
        "desviaciones": "Sin desviaciones críticas"
    },
    "forecast": {
        "facturacion": {
            "actual_3m": "US$ 25 000",
            "valor_3m": "US$ 30 000",
            "dev_3m": "+20 %",
            "actual_6m": "US$ 50 000",
            "valor_6m": "US$ 60 000",
            "dev_6m": "+20 %",
            "actual_1y": "US$ 100 000",
            "valor_1y": "US$ 120 000",
            "dev_1y": "+20 %"
        },
        "trabajo": {
            "actual_3m": "60 %",
            "valor_3m": "75 %",
            "dev_3m": "+15 %",
            # …igual para 6m y 1y…
        }
    },
    "riesgos": [
        {"titulo": "Dependencia X", "descripcion": "Proveedor tardío", "mitigacion": "Plan B con proveedor Y"}
    ],
    "acciones": [
        {"descripcion": "Definir roadmap Q3", "responsable": "CPO", "fecha_limite": "2025-08-01"}
    ]
}

output = template.render(**context)
with open(f"bitacora/revision_{context['mes_nombre']}_{context['año']}.md", "w") as f:
    f.write(output)
