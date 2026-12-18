from abc import ABC, abstractmethod 

class Persona(ABC):
    def __init__(self, nombre,edad):
        self.nombre = nombre
        self.edad = edad

    @abstractmethod
    def presentarse(self):
        pass

class Estudiante(Persona):
    def __init__(self, nombre,edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera 
        self.notas = []
    def presentarse(self):
        print(f"hola soy {self.nombre} de {self.carrera}")

    def agregar_nota(self, nota):
        if nota >= 0 and nota <= 10:
            self.notas.append(nota)
        else:
            print("Inválida")
    def ver_notas(self):
        for i in self.notas:
            print(i,"")
    def promedio(self):
        if len(self.notas )==0:
            print("No hay notas")
        else:
            promedio = sum (self.notas) / len(self.notas)
            print(f"Promedio: {round(promedio, 2)}") 
class Profesor(Persona):
    def __init__(self, nombre, edad, materia, salario):
        super().__init__(nombre, edad)
        self.materia = materia
        self.salario = salario
    def presentarse(self):
        print(f"Hola soy el profedor: {self.nombre}, tengo {self.edad}, instuyo la asignatura {self.materia} y mi salario es :{self.salario}")
    def dar_clase(self):
        print(f"{self.nombre} está dando clase de {self.materia}")
estudiantes = []
while True:
    var = input ("\n=== Sistema Escolar === \n1.Agregar estudiante \n2. Agregar nota \n3. Ver promedio\n0. Salir")
    var = int (var)
    if var == 0 :
        break
    elif var == 1:
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        carrera = input("Carrera: ")
        nuevo = Estudiante(nombre, edad, carrera)  # creás el objeto
        estudiantes.append(nuevo)                  # lo guardás en la lista
        print(f"✅ {nombre} agregado!")
    elif var == 2:
        nombre = input("¿A qué estudiante le agregás nota? ")
        for e in estudiantes:
            if e.nombre == nombre:
                nota = float(input("Nota: "))
                e.agregar_nota(nota)