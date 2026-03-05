suma = 0

for i in range(1,11):

    while True:

        try:
            calificacion = float(input(f"Ingrese la calificacion {i}: "))

            if 0 <= calificacion <= 100:
                suma = suma + calificacion
                break
            else:
                print("Error: la calificacion debe estar entre 0 y 100")

        except:
            print("Error: debes ingresar un numero")

promedio = suma / 10

print("El promedio es:", promedio)