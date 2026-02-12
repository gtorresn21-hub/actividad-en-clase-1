def analizar_ventas (lista):
    mayor = max(lista)
    menor = min(lista)
    promedio = sum(lista) / len(lista)
    return mayor, menor, promedio

ventas = [1200, 850, 1020, 2100, 1750, 980]

mayor, menor, promedio = analizar_ventas(ventas)

print("venta mayor: ", mayor)
print("venta menor: ", menor)
print("promedio de venta: ", promedio)