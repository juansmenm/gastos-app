from reader import cargar_gastos
from analyzer import GastosAnalyzer
from visualizer import graficar_categorias

import json

gastos = cargar_gastos("data/gastos.csv")

analyzer = GastosAnalyzer(gastos)

print("Total:", analyzer.total_gastos())
print("Promedio:", analyzer.gasto_promedio())

categorias = analyzer.gastos_por_categoria()
print(categorias)

graficar_categorias(categorias)

# guardar resumen JSON
with open("reports/resume.json", "w") as archivo:
    json.dump(categorias, archivo, indent=4)