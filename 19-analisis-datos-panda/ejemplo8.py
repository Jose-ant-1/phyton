
import pandas as pd

# Crear un diccionario con datos
datos = {
    "Nombre": ["Ana", "Juan", "Luis", "Marta"],
    "Edad": [25, 30, 22, 28],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
}

# Convertirlo en un DataFrame
df = pd.DataFrame(datos)


df_sorted = df.sort_values(by="Edad")

# Mostrar resultado
print(df_sorted)

df.to_csv("datos_modificados.csv", index=False)