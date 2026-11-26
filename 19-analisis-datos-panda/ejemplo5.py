
import pandas as pd

# Crear un diccionario con datos
datos = {
    "Nombre": ["Ana", "Juan", "Luis", "Marta"],
    "Edad": [25, 30, 22, 28],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"]
}

# Convertirlo en un DataFrame
df = pd.DataFrame(datos)

df["Mayor de Edad"] = df["Edad"] >= 18

# Mostrar resultado
print(df)
