
import pandas as pd

# Crear un diccionario con datos
datos = {
    "Nombre": ["Ana", "Juan", "Luis", "Marta"],
    "Edad": [25, 30, 22, 28],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
}

# Convertirlo en un DataFrame
df = pd.DataFrame(datos)

df_filtrado = df[df["Edad"] > 25]

# Mostrar resultado
print(df_filtrado)
