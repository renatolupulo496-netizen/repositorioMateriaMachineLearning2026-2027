import pandas as pd
from sklearn.model_selection import train_test_split as separarRegistros
from sklearn.linear_model import LinearRegression as RegresionLineal
registrosDeEntregas = pd.read_csv("entregas.csv")
listaDeDistancias = []
listaDeTiempos = []
indiceDelRegistro = 0
while indiceDelRegistro < len(registrosDeEntregas):
    registroActual = registrosDeEntregas.iloc[indiceDelRegistro]
    for nombreDeColumna in registrosDeEntregas.columns:
        if nombreDeColumna == "Distancia_km":
            if pd.notna(registroActual[nombreDeColumna]):
                if pd.notna(registroActual["Tiempo_Entrega"]):
                    listaDeDistancias.append(registroActual[nombreDeColumna])
                    listaDeTiempos.append(registroActual["Tiempo_Entrega"])
    indiceDelRegistro += 1
distanciasProcesadas = pd.DataFrame({"Distancia_km": listaDeDistancias})
tiemposProcesados = pd.Series(listaDeTiempos)
distanciasEntrenamiento, distanciasPrueba, tiemposEntrenamiento, tiemposPrueba = separarRegistros(distanciasProcesadas, tiemposProcesados, test_size=0.30, random_state=42)
modeloDePrediccion = RegresionLineal()
modeloDePrediccion.fit(distanciasEntrenamiento, tiemposEntrenamiento)
print("Proceso de entrenamiento finalizado correctamente")
print("Cantidad de registros utilizados:", len(distanciasEntrenamiento))
print("Pendiente del modelo:", modeloDePrediccion.coef_[0])
print("Intercepto del modelo:", modeloDePrediccion.intercept_)