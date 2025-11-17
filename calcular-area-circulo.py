# 1.solicite al usuario  que ingrese el radio del circulo
import math


radio=float (input("por favor,ingrese el radio del circulo: "))

# 2. calcular el area del circulo utilizando la formula área= π * radio^2 

area= math.pi * (radio**2)

# 3. mostrar al usuario el area calculada

print("El area del circulo con radio", radio, "es: ", area)