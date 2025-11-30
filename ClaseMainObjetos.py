# Importamos las clases para usarlas aquí
from Carro import Carro
from Carro_Electrico import CarroElectrico

# Creamos un carro normal a gasolina
carro_gasolina = Carro("Chevrolet", "Verde", 240)

# Probamos los métodos del carro
print(carro_gasolina.encender())
print(carro_gasolina.acelerar(80))
print(carro_gasolina.frenar())
print(carro_gasolina, "\n")  # Impresión del objeto usando __str__


# Creamos un carro eléctrico (hereda de Carro)
carro_electrico = CarroElectrico("Honda", "gris", 200, 100)

# Probamos sus métodos personalizados
print(carro_electrico.encender())
print(carro_electrico.acelerar(100))
print(carro_electrico.acelerar(200))  # limita velocidad + consumo batería
print(carro_electrico.frenar())
print(carro_electrico)
