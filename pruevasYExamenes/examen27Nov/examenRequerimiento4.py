import pandas as pd
from sklearn.model_selection import train_test_split as dividir_datos
from sklearn.linear_model import LinearRegression as ModeloLineal
ARCHIVO_DE_REGISTROS = "entregas.csv"
PORCENTAJE_DE_PRUEBA = 0.30
SEMILLA_ALEATORIA = 42
CONFIGURACION_DE_VARIABLES = [
    {"columna": "Distancia_km", "tipo": "independiente"},
    {"columna": "Tiempo_Entrega", "tipo": "dependiente"}
]
def prepararModeloDeEntrenamiento():
    registrosDisponibles = pd.read_csv(ARCHIVO_DE_REGISTROS)
    variablesSeleccionadas = {}
    def seleccionarColumnasDelArchivo():
        contadorDeVariables = 0
        while contadorDeVariables < len(CONFIGURACION_DE_VARIABLES):
            configuracionActual = CONFIGURACION_DE_VARIABLES[contadorDeVariables]
            for nombreDeColumna in registrosDisponibles.columns:
                if nombreDeColumna == configuracionActual["columna"]:
                    if configuracionActual["tipo"] == "independiente":
                        variablesSeleccionadas["entrada"] = registrosDisponibles[[nombreDeColumna]]
                    else:
                        variablesSeleccionadas["salida"] = registrosDisponibles[nombreDeColumna]
            contadorDeVariables += 1
    def verificarVariablesSeleccionadas():
        for posicion in range(len(variablesSeleccionadas)):
            nombreDeVariable = list(variablesSeleccionadas.keys())[posicion]
            print(f"Variable procesada: {nombreDeVariable}")
            print(f"Cantidad de registros: {len(variablesSeleccionadas[nombreDeVariable])}")
    seleccionarColumnasDelArchivo()
    verificarVariablesSeleccionadas()
    datosEntrada, datosPrueba, resultadosEntrada, resultadosPrueba = dividir_datos(
        variablesSeleccionadas["entrada"],
        variablesSeleccionadas["salida"],
        test_size=PORCENTAJE_DE_PRUEBA,
        random_state=SEMILLA_ALEATORIA
    )
    def ejecutarEntrenamientoDelModelo():
        instanciaDeRegresion = ModeloLineal()
        instanciaDeRegresion.fit(datosEntrada, resultadosEntrada)
        print("El entrenamiento de la regresión ha finalizado correctamente")
        return instanciaDeRegresion
    return ejecutarEntrenamientoDelModelo()
modeloDeEntregas = prepararModeloDeEntrenamiento()