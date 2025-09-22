
# Paso 1: olicite al usuario que ingrese el radio del circulo que quiere calcular

import math


radio = float(input("Por favor, ingrese el radio del circulo: "))
# se debe castear a float porque puede que el radio sea un decimal


# Paso 2 : Calcular el area del circulo utilizando la formula area = π * radio^2

area = math.pi * (radio**2)

# Paso 3: Mostrar al usuario el area calculada 
print("El área del ciculo con radio", radio, "es:", area)
