#Crear una clase llamada Carro que tenga los atributos marca, modelo y año.
class Carro:
    def __init__(self,marca,color,velocidad_Max):
        self.marca = marca #Marca carro
        self.color = color #Color carro
        self.velocidad = 0 #Velocidad inicial
        self.velocidad_Max = velocidad_Max #Limite de velocidad
        self.encendido = False #Inicia apagado

    #Metodos para encender el carro
    def encender(self):
        if not self.encendido:
            self.encendido = True
            return f"el carro {self.marca} ha sido encendido."
        return f"el carro {self.marca} ya está encendido."

    #Metodo para acelerar el carro
    def acelerar(self,aumento):
        if not self.encendido:
            return "No puedes acelerar un carro apagado."
        
        #Si la velocidad no supera el maximo, se aumenta la velocidad:
        if self.velocidad + aumento <= self.velocidad_Max:
            self.velocidad += aumento
        else:
            #Si supera el maximo,queda en velocidad maxima
            self.velocidad = self.velocidad_Max
        return f"La velocidad actual del carro {self.marca} es {self.velocidad} km/h."

    #Metodo para frenar el carro
    def frenar(self):
        self.velocidad = 0 #La velocidad al frenar queda en 0
        return f"El {self.marca} se ha detenido."

    #Representacion en texto del objeto
    def __str__(self):
        return f"Carro {self.marca} de color {self.color}"

