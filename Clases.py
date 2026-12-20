

class Player:
    def __init__(self,id , name, birth, height, weight, status, position, obs):
        self.__id = id
        
        if name == "":
            raise ValueError("El nombre no puede estar vacío")
        else:
            self.__name = name
        
        if birth == "":
            raise ValueError("La fecha de nacimiento no puede estar vacía")
        else: 
            self.__birth = birth
        
        if height <= 0:
            raise ValueError("La altura debe ser un número positivo")
        else:
            self.__height = height
        
        if weight <= 0:
            raise ValueError("El peso debe ser un número positivo")
        else:
            self.__weight = weight
        
        if status not in ["Activo", "Inactivo"]:
            raise ValueError("El estado debe ser 'Activo' o 'Inactivo'")
        else:
            self.__status = status
        
        if position not in ["Portero", "Defensa", "Centrocampista", "Delantero"]:
            raise ValueError("La posición debe ser 'Portero', 'Defensa', 'Centrocampista' o 'Delantero'")
        else:
            self.__position = position        
        
        self.obs = obs
     
     
    #Metodos para cambiar datos
    
    
    def change_status(self,newstatus):
        if newstatus in ["Activo", "Inactivo"]:
            self.__status = newstatus
        else:
             raise ValueError("El estado debe ser 'Activo' o 'Inactivo'")
    
    def change_position(self, newposition):
        if newposition in ["Portero", "Defensa", "Centrocampista", "Delantero"]:
            self.__position = newposition
        else:
            raise ValueError("La posición debe ser 'Portero', 'Defensa', 'Centrocampista' o 'Delantero'")
    
    def change_weight(self,neweight):
        if neweight>0:
            self.__weight = neweight
        else:
             raise ValueError("El peso debe ser positivo")

    def check_age(self):
        from datetime import date
        current_date = date.today()
        birth_date = date.fromisoformat(self.__birth)
                    
        age = current_date.year - birth_date.year 
                    
        if current_date.month < birth_date.month:
                        age-=1
                    
        elif current_date.month == birth_date.month:
            if current_date.day < birth_date.day:
                            age-=1 
        return int(age)

    
    def __str__(self):
            return f"Nombre: {self.__name} \nId: {self.__id} \nEdad: {self.check_age()} años \nPosicion: {self.__position} \nEstado: {self.__status} \nAltura: {self.__height} m \nPeso: {self.__weight} kg \n"
    
    
    #Metodos para visualizar datos
    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_birth(self):
        return self.__birth
    def get_height(self):
        return self.__height
    def get_weight(self):
        return self.__weight
    def get_status(self):
        return self.__status
    def get_position(self):
        return self.__position



class TrainingSession:
    def __init__(self, id, name ,training_date, description, tr_aproach, duration, load, obs):
        self.__id = id
        
        if training_date == "":
            raise ValueError("La fecha no puede estar vacía")
        else:
            self.__date = training_date
        self.name = name
        self.description = description

        if tr_aproach not in ["tactico","fisico","tecnico"]:
            raise ValueError("El tipo debe ser 'Táctico', 'Físico' o 'Técnico'o 'Recuperacion'")
        else:
            self.__tr_aproach= tr_aproach
        
        if duration <= 0:
            raise ValueError("La duración debe ser un número positivo")
        else:
            self.duration = duration
        
        self.load = load
        self.obs = obs


    #Metodos para cambiar datos
    
    def change_date(self,newdate):
        self.__date = newdate
    
    def change_tr_aproach(self,newtr_aproach):
        self.__tr_aproach = newtr_aproach

   
    #Metodos para visualizar datos
    def get_id(self):
        return self.__id
    def get_trainingdate(self):
        return self.__date
    def get_tr_aproach(self):
        return self.__tr_aproach

    def __str__(self):
            return f"Fecha: {self.__date} \nDescripcion: {self.description} \nEnfoque de entrenamiento: {self.__tr_aproach} \nDuracion: {self.duration} \nCarga de trabajo: {self.load} \nObservaciones: {self.obs} \n"
    
    

class Match:
    def __init__(self, id, date, rival, own_goal , op_goal , obs):
        self.__id = id
        
        if date== "":
            raise ValueError("La fecha no puede estar vacía")
        else:
            self.__date = date
        
        if rival == "":
            raise ValueError("El rival no puede estar vacío")
        else:
            self.rival = rival
        
        if own_goal < 0:
            raise ValueError("Los goles propios deben ser un número no negativo")
        else:
            self.__owngoal = own_goal
        
        if op_goal < 0:
            raise ValueError("Los goles del rival deben ser un número no negativo")
        else:
            self.__opgoal = op_goal
        
        self.obs = obs

    def update_score(self,newown_goal,newop_goal):
        self.__owngoal = newown_goal
        self.__opgoal = newop_goal
    def give_results(self):
        if self.__owngoal > self.__opgoal:
            return "Victoria"
        if self.__owngoal == self.__opgoal:
                    return "Empate"
        if self.__owngoal < self.__opgoal:
                    return "Derrota"

    def goals_dif(self):
        return self.__owngoal - self.__opgoal

    

    #Metodos para visualizar datos
    def get_id(self):
            return self.__id
    def get_date(self):
            return self.__date
    def get_owngoal(self):
            return self.__owngoal
    def get_opgoal(self):
            return self.__opgoal

    def __str__(self):
            return f"Fecha: {self.__date} \nRival: {self.rival} \nGoles marcados a favor: {self.__owngoal} \nGoles marcados en contra: {self.__opgoal} \nObservaciones: {self.obs} \n"


class Team:
    def __init__(self,id, name):
        self.__id = id
        self.__name = name
          
          
        self.__playerslist = []

        self.__tr_sessions = []

        self.__matches = []

    def get_id(self):
        return self.__id
    def get_name(self):
        return self.__name
    def get_playerlist(self):
         return self.__playerslist
    def get_trsessions(self):
             return self.__tr_sessions
    def get_matches(self):
             return self.__matches
    

    def addplayer(self, player):
        newplayers = self.get_playerlist()
        newplayers.append(player)
        if len(newplayers) > len(self.get_playerlist):
            self.__playerslist = newplayers
            return f"Jugador {player.get_name()} añadido a {self.get_name()}"
        else:
             raise ValueError("Error al añadir jugador, porfavor intente nuevamente")

    def addtraining(self,training):
        newtraining = self.get_trsessions()
        newtraining.append(training)
        if len(newtraining) > len(self.get_playerlist):
             self.__tr_sessions = newtraining
             return f"Sesion de entrenamiento {training.get_id()} añadido a {self.get_name()}"
        else:
             raise ValueError("Error al añadir sesion, porfavor intente nuevamente")

    def addmatch(self,match):
         newmatch = self.get_matches()
         newmatch.append(match)
         if len(newmatch) > len(self.get_matches):
            self.__tr_sessions = newmatch
            return f"Partido {match.get_id()} añadido a {self.get_name()}"
         else:
            raise ValueError("Error al añadir partido, porfavor intente nuevamente")

    def search_pl_name(self,name)