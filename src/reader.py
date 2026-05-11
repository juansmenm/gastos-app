import csv

def cargar_gastos(ruta):
    gastos = []

    with open(ruta, newline="") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            fila["monto"] = float(fila["monto"])
            gastos.append(fila)
        
    return gastos