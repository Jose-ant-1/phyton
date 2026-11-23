try:
    valor1 = int(input("Ingrese dividendo: "))
    valor2 = int(input("Ingrese divisor: "))
    division=valor1/valor2
    print(f"El resultado de la división es {division}", )
except ZeroDivisionError:
    print("Gracioso, no se puede dividir por cero.")
except ValueError:
    print("Gracioso, los valores a ingresar deben ser enteros")
