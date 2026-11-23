meses=("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")

try:
    nromes = int(input("Ingrese un número de mes [1-12]: "))
    if nromes > 0:
        print(meses[nromes - 1])
    else:
        print("Gracioso, el número tieneq que estar entre el 1 y el 12")
except IndexError:
    print("Gracioso, el número tieneq que estar entre el 1 y el 12")


