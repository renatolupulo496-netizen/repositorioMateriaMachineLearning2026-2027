import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split as separar_registros
from sklearn.linear_model import LinearRegression as RegresionLineal
from sklearn.metrics import mean_absolute_error as error_absoluto_medio
from sklearn.metrics import mean_squared_error as error_cuadratico_medio
registros_de_entregas = pd.read_csv("entregas.csv")
lista_de_distancias = []
lista_de_tiempos = []
indice_del_registro = 0
while indice_del_registro < len(registros_de_entregas):
    registro_actual = registros_de_entregas.iloc[indice_del_registro]
    for nombre_de_columna in registros_de_entregas.columns:
        if nombre_de_columna == "Distancia_km":
            if pd.notna(registro_actual[nombre_de_columna]):
                if pd.notna(registro_actual["Tiempo_Entrega"]):
                    lista_de_distancias.append(registro_actual[nombre_de_columna])
                    lista_de_tiempos.append(registro_actual["Tiempo_Entrega"])
    indice_del_registro += 1
variable_independiente = pd.DataFrame({"Distancia_km": lista_de_distancias})
variable_dependiente = pd.Series(lista_de_tiempos)
PORCENTAJE_DE_PRUEBA = 0.30
SEMILLA_ALEATORIA = 42
distancias_entrenamiento, distancias_prueba, tiempos_entrenamiento, tiempos_prueba = separar_registros(variable_independiente, variable_dependiente, test_size=PORCENTAJE_DE_PRUEBA, random_state=SEMILLA_ALEATORIA)
print("Registros destinados al entrenamiento:", len(distancias_entrenamiento))
print("Registros destinados a las pruebas:", len(distancias_prueba))
modelo_de_prediccion = RegresionLineal()
modelo_de_prediccion.fit(distancias_entrenamiento, tiempos_entrenamiento)
tiempos_estimados = modelo_de_prediccion.predict(distancias_prueba)
resultados_de_errores = {
    "MAE": error_absoluto_medio(tiempos_prueba, tiempos_estimados),
    "MSE": error_cuadratico_medio(tiempos_prueba, tiempos_estimados)
}
resultados_de_errores["RMSE"] = np.sqrt(resultados_de_errores["MSE"])
print("Resultados de la evaluacion del modelo:")
for nombre_del_error, valor_del_error in resultados_de_errores.items():
    print(f"{nombre_del_error}: {valor_del_error:.2f}")