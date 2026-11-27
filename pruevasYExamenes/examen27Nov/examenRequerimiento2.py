import pandas as bibliotecaDatos
import matplotlib.pyplot as bibliotecaGraficos
registrosDeEntregas = bibliotecaDatos.read_csv("entregas.csv")
listaDeDistancias = []
listaDeTiempos = []
indiceDelRegistro = 0
while indiceDelRegistro < len(registrosDeEntregas):
    registroActual = registrosDeEntregas.iloc[indiceDelRegistro]
    for nombreDeColumna in registrosDeEntregas.columns:
        if nombreDeColumna == "Distancia_km":
            if bibliotecaDatos.notna(registroActual[nombreDeColumna]):
                if bibliotecaDatos.notna(registroActual["Tiempo_Entrega"]):
                    listaDeDistancias.append(registroActual[nombreDeColumna])
                    listaDeTiempos.append(registroActual["Tiempo_Entrega"])
    indiceDelRegistro += 1
bibliotecaGraficos.scatter(listaDeDistancias, listaDeTiempos, color="green", label="Registro de entregas")
bibliotecaGraficos.title("Relación entre recorrido y duración de entrega")
bibliotecaGraficos.xlabel("Kilómetros recorridos")
bibliotecaGraficos.ylabel("Minutos empleados")
bibliotecaGraficos.legend()
print("A mayor distancia recorrida, mayor tiempo estimado de entrega.")
print("La tendencia positiva permite utilizar una regresión lineal.")
bibliotecaGraficos.show()