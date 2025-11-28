"""
CONTEXTO:
El zoologico emplea veterinarios, cuidadores, guias turisticos
y personal de mantenimiento, cada uno con funciones especializadas.

REQUERIMIENTOS:
1. Crear clase abstracta "EmpleadoZoo" (ABSTRACCION):
  - Atributos privados: nombre, codigo, especialidad, años_experiencia
  - Atributo protegido: _area_asignada
  - Metodo abstracto: calcular_salario()
  - Metodo abstracto: realizar_tarea_principal()
  - Metodo concreto: registrar_turno(fecha)

2. Clases derivadas (HERENCIA):
  - Veterinario: titulo, animales_especializacion, clinica_asignada
  - Cuidador: grupo_animales, horario_alimentacion, entrenamiento
  - GuiaTuristico: idiomas, ruta_tour, capacidad_grupo
  - Mantenimiento: area_mantenimiento, tipo_tareas, equipos

3. ENCAPSULAMIENTO:
  - Salario privado con especialización
  - Metodo privado __calcular_bono_riesgo()
  - Evaluaciones protegidas

4. POLIMORFISMO:
  - calcular_salario(): Veterinario (alto), Cuidador (medio),
    Guia (bajo + propinas), Mantenimiento (medio)
  - realizar_tarea_principal() totalmente diferente

ENTREGABLES:
- Implementar todas las clases
- Crear equipo completo del zoologico
- Asignar areas y tareas
- Calcular planilla mensual


"""

import os
def limpiar_terminal():
    os.system("cls")
    limpiar_terminal()


from abc import ABC, abstractmethod    # herramientas para clases abstractas
from datetime import datetime    # importa datetime para manejar fechas

class EmpleadoZoo(ABC):    #se crea clase abstracta que va servir de plantilla para otros empleados del zoologico
    def __init__(self, nombre, codigo, especialidad, anios_experiencia ):    #el constructor donde se van a ingresar los datos en general de cualquier empleado del zoo
        self.__nombre = nombre    #las variables privadas van con dos guin bajo y no se deben modificar por fuera de la clase
        self.__codigo = codigo
        self.__especialidad = especialidad
        self.__anios_experiencia = anios_experiencia
        self._area_asignada = None    #el area asignada empieza con none y despues se asigna
        self.__salario = 0    #se inicia en 0
        self._evaluaciones = []    #lista para guardar las evaluaciones
        self.__turnos = []    # Lista de turnos de empleado que es privada

#@property se crea para acceder a un atributo de manera controloada sin romper la encapsulacion
    @property
    def nombre(self):
        return self.__nombre

    @property
    def codigo(self):
        return self.__codigo

    @property
    def especialidad(self):
        return self.__especialidad

    @property
    def anios_experiencia(self):
        return self.__anios_experiencia

    @property
    def salario (self):
        return self.__salario

# registra un turno convirtiendo un string a fecha
    def registrar_turno(self,fecha):    #Si la fecha viene como cadena
        if isinstance(fecha, str):    #se convierte a objeto datetime
            fecha = datetime.strptime(fecha, "%y, %m, %d")
            self._evaluaciones.append(fecha)

    def _agregar_evaluacio(self, evaluacion):  #se agrega evaluacion nueva a empleado
        self._evaluaciones.append(evaluacion)

#aqui se crean los metodos abstractos
    @abstractmethod
    def calcular_salario(self):
        pass
#las clases que heredan deben tener este metodo
    @abstractmethod
    def realizar_tarea_principal(self):
        pass

#metodos
    def __calcular_bono_riesgo(self):    #metodo privado que calcula el bono de riesgo
        riesgo_dict = {"veterinario": 500,
                       "cuidador": 200,
                       "guia_turistico":100,
                       "mantenimiento": 300}
        return riesgo_dict.get(self.__especialidad, 0)     # se busca el bono según especialidad y si no existe se usa 0

    def _set_salario(self, base):    # metodo protegido para dar con el salario final
        bono = self.__calcular_bono_riesgo()
        self.__salario = base + bono    #que es base+bono

#clases que heredan de la clase EmpleadoZoo o simplemente clases hijas
class Veterinario(EmpleadoZoo):
    def __init__(self, nombre, codigo, anios_experiencia, titulo, animales_especializacion, clinica_asignada):    #constructor de veterinario
        super().__init__(nombre, codigo, "veterinario", anios_experiencia)    #se llama al constructor padre
        self.titulo = titulo    #variables del veterinario
        self.animales_especializacion = animales_especializacion
        self.clinica_asignada = clinica_asignada

    def calcular_salario(self):     #aqui se calcula el salario del veterinario
        base = 5000 + 300 * self.anios_experiencia
        self._set_salario(base)
        return self.salario

    def realizar_tarea_principal(self):    #la tarea que hace el veterinario en el zoologico
        return f"tratar los animales en {self.clinica_asignada}"

#se crea clase cuidador
class Cuidador(EmpleadoZoo):
    def __init__(self, nombre, codigo, anios_experiencia, grupo_animales, horario_alimentacion, entrenamiento):
        super().__init__(nombre, codigo, "Cuidador", anios_experiencia)
        self.grupo_animales = grupo_animales
        self.horario_alimentacion = horario_alimentacion
        self.entrenamiento = entrenamiento
    def calcular_salario(self):
        base = 3000 + 150 * self.anios_experiencia
        self._set_salario(base)
        return self.salario

    def realizar_tarea_principal(self):
        return f"alimentar y cuidar al grupo de animales: {self.grupo_animales}"

#se crea clase  GuiaTuristico
class GuiaTuristico(EmpleadoZoo):
    def __init__(self, nombre, codigo, anios_experiencia, idiomas, ruta_tour, capacidad_grupo):
        super().__init__(nombre, codigo, "GuiaTuristico", anios_experiencia)
        self.idiomas = idiomas
        self.ruta_tour = ruta_tour
        self.capacidad_grupo = capacidad_grupo

    def calcular_salario(self):
        base = 2000 + 100 * self.anios_experiencia
        self._set_salario(base)
        return self.salario

    def realizar_tarea_principal(self):
        return f"guiar tours por la ruta: {self.ruta_tour} en idiomas {', '.join(self.idiomas)} "

#se crea clase Mantenimiento
class Mantenimiento(EmpleadoZoo):
    def __init__(self, nombre, codigo, anios_experiencia, area_mantenimiento, tipo_areas, equipos ):
        super().__init__(nombre, codigo, "mantenimiento", anios_experiencia)
        self.area_mantenimiento = area_mantenimiento
        self.tipo_areas = tipo_areas
        self.equipos = equipos

    def calcular_salario(self):
        base = 3200 + 120 * self.anios_experiencia
        self._set_salario(base)
        return self.salario

    def realizar_tarea_principal(self):
        return f"realizar tareas de mantenimiento en {self.area_mantenimiento} usando equipos {', '.join(self.equipos)}"


#creacion del equipo completo
equipo_zoologico = [
    Veterinario("Ana Lopez", "VET01", 10, "Medicina Veterinaria", ["Mamíferos", "Reptiles"], "Clinica Central"),
    Veterinario("Juan Perez", "VET02", 5, "Medicina Veterinaria", ["Aves"], "Clinica Norte"),
    Veterinario("Sara Gomez", "VET03", 8, "Medicina Veterinaria", ["Acuáticos"], "Clinica Sur"),

    Cuidador("Luis Martínez", "CUI01", 7, ["Mamíferos"], "8am-4pm", "Especialista en comportamiento animal"),
    Cuidador("Marta Díaz", "CUI02", 4, ["Aves"], "7am-3pm", "Nutrición animal"),
    Cuidador("Pedro Sánchez", "CUI03", 6, ["Reptiles"], "9am-5pm", "Veterinaria básica"),

    GuiaTuristico("Elena Ruiz", "GUI01", 3, ["Español", "Inglés"], "Ruta clásica", 20),
    GuiaTuristico("Carlos Torres", "GUI02", 5, ["Español", "Francés"], "Ruta educativa", 15),
    GuiaTuristico("Laura Méndez", "GUI03", 2, ["Español", "Alemán"], "Ruta nocturna", 10),

    Mantenimiento("José Vargas", "MAN01", 9, "Áreas verdes", ["Jardinería", "Limpieza"], ["Cortadora", "Manguera"]),
    Mantenimiento("Rosa Flores", "MAN02", 6, "Infraestructura", ["Electricidad", "Plomería"],
                  ["Taladro", "Multímetro"]),
    Mantenimiento("Miguel Herrera", "MAN03", 4, "Equipos", ["Reparación mecánica"], ["Llave inglesa", "Soldadora"])
]

#asignar areas y tareas (ejemplo) si no tiene area se le pone general
for empleado in equipo_zoologico:
    empleado._area_asignada = empleado._area_asignada or "General"

# Calcular planilla mensual

def calcular_planilla_mensual(equipo):
    total = 0
    for empleado in equipo:
        total += empleado.calcular_salario()
    return total

# ejecucion ejemplo

planilla = calcular_planilla_mensual(equipo_zoologico)

for empleado in equipo_zoologico:
    print(f"{empleado.nombre}: {empleado.realizar_tarea_principal()} - Salario: ${empleado.calcular_salario():.2f}")

print(f"\nPlanilla mensual total del zoológico: ${planilla:.2f}")







