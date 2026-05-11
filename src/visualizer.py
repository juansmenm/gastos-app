import matplotlib.pyplot as plt

def graficar_categorias(datos):

    categorias = list(datos.keys())
    montos = list(datos.values())

    plt.bar(categorias, montos)

    plt.title("Gastos por Categoría")
    plt.xlabel("Categoría")
    plt.ylabel("Monto")

    plt.show()