while True:
    try:
        valor1 = int(input("Ingrese primer valor: "))
        valor2 = int(input("Ingrse segundo valor: "))
        suma = valor1 + valor2
        print(f"La suma es{suma}")
    except ValueError:
        print("Debe ingresar números.")
    respuesta = input("Desea ingresar otro par de valores? [s/n]: ")
    if respuesta == "n":
        break