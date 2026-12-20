from datetime import date
fecha_actual = date.today()

class Deportista:
    def __init__(self,id , nombre, nacimiento, altura, peso, estado, posicion, observacion):
        self.__id = id
        
        if nombre == "":
            raise ValueError("El nombre no puede estar vacío")
        else:
            self.__nombre = nombre
        
        if nacimiento == "":
            raise ValueError("La fecha de nacimiento no puede estar vacía")
        else: 
            self.__nacimiento = nacimiento

            fecha_nacimiento = date.fromisoformat(nacimiento)
            
            edad= fecha_actual.year - fecha_nacimiento.year 
            
            if fecha_actual.month < fecha_nacimiento.month:
                edad-=1
            
            elif fecha_actual.month == fecha_nacimiento.month:
                if fecha_actual.day < fecha_nacimiento.day:
                    edad-=1 
            
            self.__edad = edad
        
        if altura <= 0:
            raise ValueError("La altura debe ser un número positivo")
        else:
            self.__altura = altura
        
        if peso <= 0:
            raise ValueError("El peso debe ser un número positivo")
        else:
            self.__peso = peso
        
        if estado not in ["Activo", "Inactivo"]:
            raise ValueError("El estado debe ser 'Activo' o 'Inactivo'")
        else:
            self.estado = estado
        
        if posicion not in ["Portero", "Defensa", "Centrocampista", "Delantero"]:
            raise ValueError("La posición debe ser 'Portero', 'Defensa', 'Centrocampista' o 'Delantero'")
        else:
            self.__posicion = posicion        
        
        self.observacion = observacion
    
    def cambiar_estado(self,estadonuevo):
        if estadonuevo in ["Activo", "Inactivo"]:
            self.__estado = estadonuevo

    def cambiar_posicion(self, nuevaposicion):
        if self.cambiar_posicion in ["Portero", "Defensa", "Centrocampista", "Delantero"]:
            self.__posicion = nuevaposicion

    def __str__(self):
        return f"Nombre: {self.__nombre} \nId: {self.__id} \nEdad: {self.__edad} años \nPosicion: {self.__posicion} \nEstado: {self.estado} \nAltura: {self.__altura} m \nPeso: {self.__peso} kg"




Yo = Deportista(1,"Juan", "2000-10-10", 1.80, 70, "Activo", "Delantero", "Le gusta el pene")

print(Yo)