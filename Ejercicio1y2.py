#Ejercicio
print("Ejercicio N°1")
A = int(input("Ingrese el valor de A: "))
B = int(input("Ingrese el valor de B: "))
C = int(input("Ingrese el valor de C: "))
D= int(input("Ingrese el valor de D: "))

total = (A + B + C + D)
print("La sumatoria de A, B, C y D es: ", total)

print("\n")
print("Ejercicio N°2")
A = int(input("Ingrese el valor de A: "))
B = int(input("Ingrese el valor de B: "))
C = int(input("Ingrese el valor de C: "))
D= int(input("Ingrese el valor de D: "))

promedio = (total / 4)
print("El promedio de la suma de A, B, C y D es: ", promedio)

print("\n")
print("Ejercicio N°3")
N = int(input("Ingrese el valor de N: "))
M = int(input("Ingrese el valor de M: "))

if N % M == 0:
    print("Correcto, el valor de N es divisible por el de M. El resto es: ")
elif M == 0:
    print("Error, el valor de N no es divisible por 0. El resto es: ")
else:
    print("Incorrecto, el valor de N no es divisible por el de M. El resto es:")

    
    # TODO: write code...