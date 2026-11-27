import pandas as pd
conjuntoDeRegistros =pd.read_csv("entregas.csv")
nombresDeVariables = conjuntoDeRegistros.columns
contadorDeColumnas = 0
while contadorDeColumnas < len(nombresDeVariables):
    nombreDeColumnaActual = nombresDeVariables[contadorDeColumnas]
    if nombreDeColumnaActual == "Distancia_km":
        variableIndependiente = conjuntoDeRegistros[[nombreDeColumnaActual]]
    else:
        if nombreDeColumnaActual == "Tiempo_Entrega":
            variableDependiente = conjuntoDeRegistros[nombreDeColumnaActual]
    contadorDeColumnas += 1
print("Variable independiente: distancia recorrida")
print(variableIndependiente)
print("Variable dependiente: duración de la entrega")
print(variableDependiente)