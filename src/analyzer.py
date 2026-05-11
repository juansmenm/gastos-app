class GastosAnalyzer:

    def __init__(self, gastos):
        self.gastos = gastos

    def total_gastos(self):
        return sum(g["monto"] for g in self.gastos)
    
    def gasto_promedio(self):
        return self.total_gastos() / len(self.gastos)
    
    def gastos_por_categoria(self):
        categorias = {}

        for gasto in self.gastos:
            categoria = gasto["categoria"]

            if categoria not in categorias:
                categorias[categoria] = 0

            categorias[categoria] += gasto["monto"]

        return categorias