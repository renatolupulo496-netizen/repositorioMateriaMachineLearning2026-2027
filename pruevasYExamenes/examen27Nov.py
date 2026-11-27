import numpy as np
import pandas as pd

np.random.seed(7)
n = 100

distancia = np.round(np.random.uniform(1, 50, n), 1)
tiempo = np.round(8 + 1.6 * distancia + np.random.normal(0, 6, n), 1)

df = pd.DataFrame({
    "Distancia_km": distancia,
    "Tiempo_Entrega": tiempo
})

df.to_csv("entregas.csv", index=False)

print("CSV generado correctamente")