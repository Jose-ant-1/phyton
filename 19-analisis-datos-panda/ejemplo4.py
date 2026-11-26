
import pandas as pd

# Crear un diccionario con datos
datos = {
    "Nombre": ["Ana", "Juan", "Luis", "Marta"],
    "Edad": [25, 30, 22, 28],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
}

# Convertirlo en un DataFrame
df = pd.DataFrame(datos)

df_grouped = df.groupby("Ciudad")["Edad"].mean()

# Mostrar el resultado
print(df_grouped)
