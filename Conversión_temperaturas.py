"""
-Nombre del programa: Conversión_temperaturas.py
-Objetivo:Programa que convierte valores de una escala de temperatura a otra de forma automática y precisa.
-Fecha: 24/06/2026
-Programado por: CodePhoca
-Modificado por: ********

"""
print("""
╔════════════════════════════════════════════════════════════════╗
║      ¡Bienvenido al Sistema de Conversión de Temperaturas!     ║
╚════════════════════════════════════════════════════════════════╝

====================== MENÚ ======================

(1) De Celsius (°C) a Fahrenheit (°F)
(2) De Fahrenheit (°F) a Celsius (°C)
(3) De Celsius (°C) a Kelvin (K)
(4) De Kelvin (K) a Celsius (°C)
(5) De Fahrenheit (°F) a Kelvin (K)
(6) De Kelvin (K) a Fahrenheit (°F)
(7) Salir 

""")

print()
print("=========================================================")
print()

while True:
    try:
        temperatura = int(input("¿A que Temperatura deseas transformar? "))
    
    except:
        print("Solo digite el numero de lista de la convergencia, no el tipo de tempertura.")
        continue
    
    #Pasar de grados Celsius a Fahrenheit.
    if temperatura == 1:
        tipo_tempertura = float(input("Cual es la tempertura en celsius °C)? "))
        celsius_Fahrenheit = 9/5 * (tipo_tempertura) + 32
        print(f"La temperatura es de {celsius_Fahrenheit} grados Fahrenheit (°F)")
        print()
    
    #Pasar de Fahrenheit a Celsius.
    elif temperatura == 2:
        tipo_tempertura = float(input("Cual es la tempertura en Fahrenheit (°F)? "))
        Fahrenheit_celcius = 5/9 * (tipo_tempertura - 32)
        print(f"La temperatura es de {Fahrenheit_celcius} grados celcius (°C) ")
        print()
    
    #Pasar de Celsius a Kelvin.
    elif temperatura == 3:
        tipo_tempertura = float(input("Cual es la tempertura en celsius (°C)? "))
        celsius_kelvin = tipo_tempertura + 273.15
        print(f"La temperatura es de {celsius_kelvin} grados kelvin (k)")
        print()
    
    #Pasar de Kelvin a celsius.
    elif temperatura == 4:
        tipo_tempertura = float(input("Cual es la tempertura en kelvin (K)? "))
        kelvin_celsius = tipo_tempertura - 273.15
        print(f"La temperatura es de {kelvin_celsius} grados celsius (°C)")
        print()
    
    #Pasar de Fahrenheit a kelvin.
    elif temperatura == 5:
        tipo_tempertura = float(input("Cual es la tempertura en Fahrenheit (°F)? "))
        Fahrenheit_kelvin = 5/9 * (tipo_tempertura - 32) + 273.15
        print(f"La temperatura es de {Fahrenheit_kelvin} grados Kelvin (k)")
        print()
    
    #Pasar de kelvin a Fahrenheit.
    elif temperatura == 6:
        tipo_tempertura = float(input("Cual es la tempertura en kelvin (K)? "))
        kelvin_Fahrenheit = 9/5 * (tipo_tempertura - 273.15) + 32
        print(f"La temperatura es de {kelvin_Fahrenheit} grados Fahrenheit (°F)")
        print()
    
    #para salir del bucle.
    elif temperatura == 7:
        break

print("Gracias por usar el Conversión de temperaturas!!!!! ")
