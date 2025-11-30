from Carro import Carro

#La clase CarroElectrico hereda de la clase Carro
class CarroElectrico(Carro):
    def __init__(self,marca,color,velocidad_Max,bateria_max):
        #Llamamos al constructor de la clase padre Carro
        super().__init__(marca,color,velocidad_Max)
        self.bateria = bateria_max #Capacidad de la bateria en kWh
        self.bateria_max = bateria_max # Capacidad maxima

    # Método para recargar batería
    def recargar(self):
        self.bateria = self.bateria_max
        return "Batería cargada al 100%"

    # Polimorfismo: Reemplazamos acelerar() del padre
    def acelerar(self, aumento):
        if not self.encendido:
            return "El carro está apagado. Enciéndelo primero."

        if self.bateria <= 0:
            return "Batería agotada, no puedes acelerar."

        # Llamamos al método acelerar original del padre (Carro)
        mensaje_velocidad = super().acelerar(aumento)

        # Cada aceleración consume batería
        self.bateria -= 5

        # Mostramos velocidad + nivel de batería
        return f"{mensaje_velocidad} | Batería: {self.bateria}%"
    
    #Representacion en texto del objeto
    def __str__(self):
        return f"Carro electrico {self.marca} de color {self.color} con bateria de {self.bateria_max} kWh"
