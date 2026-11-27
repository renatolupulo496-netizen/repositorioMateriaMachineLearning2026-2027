import pandas as pd
datos = pd.read_csv("entregas.csv")
campos = ["Distancia_km", "Tiempo_Entrega"]
resultados = {}
for campo in campos:
    valores = datos[campo]
    resultados[campo] = {
        "Promedio": valores.mean(),
        "Mediana": valores.median(),
        "Mínimo": valores.min(),
        "Máximo": valores.max()
    }
resumen = pd.DataFrame(resultados).T.round(2)
print("Resumen estadístico de las entregas:")
print(resumen)