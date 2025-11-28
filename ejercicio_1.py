"""
CONTEXTO:
Un zoologico tiene mamiferos, aves, reptiles y acuaticos, cada grupo
con habitat, alimentacion y cuidados diferentes.

REQUERIMIENTOS:
1. Crear clase abstracta "Animal" (ABSTRACCION):
  - Atributos privados: nombre, especie, edad, peso_kg
  - Atributo protegido: _estado_salud
  - Metodo abstracto: tipo_alimentacion()
  - Metodo abstracto: calcular_costo_mantenimiento_diario()
  - Metodo concreto: registrar_chequeo_medico(fecha)

  Clases derivadas (HERENCIA):
  - Mamifero: tipo_pelaje, es_nocturno, temperatura_corporal
  - Ave: envergadura_alas, puede_volar, tipo_pico
  - Reptil: tipo_escamas, es_venenoso, temperatura_preferida
  - Acuatico: tipo_agua, profundidad_necesaria, es_agua_salada

3. ENCAPSULAMIENTO:
  - Historial medico privado
  - Metodo privado __calcular_racion_alimento()
  - Edad y peso con validaciones

4. POLIMORFISMO:
  - tipo_alimentacion(): carnivoro, herbivoro, omnivoro, insectivoro
  - calcular_costo_mantenimiento_diario() segun necesidades especifi
"""

# se crea para limpiar la terminal
import os
def limpiar_terminal():
    os.system("cls")
    limpiar_terminal()


from abc import ABC, abstractmethod    ## herramientas para clases abstractas
from datetime import datetime    # importa datetime para manejar fechas

class Animal(ABC):    #se crea clase abstracta
    def __init__(self, nombre, especie, edad, peso_kg):    #constructor que define los datos  de cualquier animal
        self.__nombre = nombre   #nombre guardado como privado
        self.__especie = especie    #especie se guarda como privada no se pueden editar por fuera
        self.edad = edad    # usar setter para validación edad y peso
        self.peso_kg = peso_kg    # usar setter para validación
        self._estado_salud = "bueno"    # salud protegida con guion bajo es visible pero no editable directamente
        self.__historial_medico = []    # lista privada donde se guardan las fechas de chequeos medicos

    # @property se crea para acceder a un atributo y leerlo de manera controlada
    @property
    def edad(self):
        return self.__edad

    # Setter para validar que la edad no sea negativa
    @edad.setter
    def edad(self, valor):
        if valor < 0:
            raise ValueError("la edad no puede ser negativa")
        self.__edad = valor    #si es valida se guarda el resultado como privado


    @property
    def peso_kg(self):
        return self.__peso_kg

    @peso_kg.setter     #valida que el peso sea mayor que cero
    def peso_kg(self, valor):
        if valor <= 0:
            raise ValueError("el peso debe ser mayor que cero")
        self.__peso_kg = valor

# se crea metodo abstracto para definir qué come el animal
    @abstractmethod
    def tipo_alimentacion(self):    #metodo abstracto para definir la alimentacion del animal
        pass

    @abstractmethod
    def calcular_costo_mantenimiento_diario(self):   #metodo abstracto para ver el costo de su mantinimento diario
        pass

    def registrar_chequeo_medico(self, fecha):    #se registra un chequeo medico guardado a la fecha
        try:
            fecha_obj = datetime.strptime(fecha, "%Y-%m-%d")    # aqui se convierte el string a fecha
            self.__historial_medico.append(fecha_obj)    #aqui lo agrega al historial
            self._estado_salud = "chequeado"    #cambia el estado de salud
        except ValueError:
            raise ValueError("formato de fecha invalido se debe usar AAAA-MM-DD")

    def __calcular_racion_alimento(self):    # metodo privado para calcular la ración de comida segun el peso
        factor = 0.05
        return self.peso_kg * factor

    def obtener_historial_medico(self):    # devuelve el historial medico como lista de strings de fechas
        return [f.fecha() if isinstance(f, datetime) else f for f in self.__historial_medico]


#se crea clase para mamiferos heredada de la clase principal que es Animal
class Mamifero(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_pelaje, es_nocturno, temperatura_corporal):
        super().__init__(nombre, especie, edad, peso_kg)    #llamma al constructor que es animal
        self.tipo_pelaje = tipo_pelaje
        self.es_nocturno = es_nocturno
        self.temperatura_corporal = temperatura_corporal

    def tipo_alimentacion(self):    #se muestra el tipo de alimentacion
        return "omnivoro"    # todos los animales aqui son omnivoros

    def calcular_costo_mantenimiento_diario(self):    #se calcula el costo de su mantenimiento diario
        base = 15
        peso_factor = 0.3 * self.peso_kg
        nocturno_extra = 5 if self.es_nocturno else 0
        return base + peso_factor + nocturno_extra

#se crea la clase aves
class Ave(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, envergadura_alas, puede_volar, tipo_pico):
        super().__init__(nombre, especie, edad, peso_kg)
        self.envergadura_alas = envergadura_alas
        self.puede_volar = puede_volar
        self.tipo_pico = tipo_pico

    def tipo_alimentacion(self):    #se define sutipo de alimentacion
        return "herbivoro"    # todas las aves aqui comen plantas


    def calcular_costo_mantenimiento_diario(self):    #se calcula el costo de su mantenimiento
        base = 10
        vuelo_extra = 3 if self.puede_volar else 0
        return base + vuelo_extra + (0.2 * self.peso_kg)    #el costo depende de peso y si puede volar

#se crea clase para reptiles
class Reptil(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_escamas, es_venenoso, temperatura_preferida):
        super().__init__(nombre, especie, edad, peso_kg)
        self.tipo_escamas = tipo_escamas
        self.es_venenoso = es_venenoso
        self.temperatura_preferida = temperatura_preferida

    def tipo_alimentacion(self):
        return "carnivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 8
        veneno_extra = 7 if self.es_venenoso else 0
        temp_factor = 0.1 * self.temperatura_preferida
        return base + veneno_extra + temp_factor

#se crea clase para animales acuaticos
class Acuatico(Animal):
    def __init__(self, nombre, especie, edad, peso_kg, tipo_agua, profundidad_necesaria, es_agua_salada):
        super().__init__(nombre, especie, edad, peso_kg)
        self.tipo_agua = tipo_agua
        self.profundidad_necesaria = profundidad_necesaria
        self.es_agua_salada = es_agua_salada

    def tipo_alimentacion(self):
        return "insectivoro"

    def calcular_costo_mantenimiento_diario(self):
        base = 12
        profundidad_factor = 0.25 * self.profundidad_necesaria
        agua_salada_extra = 5 if self.es_agua_salada else 0
        return base + profundidad_factor + agua_salada_extra

# aqui creamos un inventario de animales


inventario = [
    Mamifero("Leonardo", "Leon", 5, 190, "Corto", False, 37.5),
    Mamifero("yogi", "Oso", 8, 220, "Denso", True, 38.0),
    Mamifero("gloria", "Elefante", 12, 5400, "Corto", False, 36.8),

    Ave("Paco", "canario", 2, 5, 1.2, True, "corto"),
    Ave("Lola", "Guacamayo", 4, 3, 1.5, True, "curvo"),
    Ave("Rafael", "Pinguino", 3, 7, 0.5, False, "recto"),

    Reptil("lupita", "Serpiente", 3, 2, "Escamas lisas", True, 30),
    Reptil("Ramón", "Tortuga", 50, 400, "Escamas duras", False, 25),
    Reptil("Cleo", "Iguana", 7, 6, "Escamas rugosas", False, 28),

    Acuatico("Nemo", "Pez payaso", 1, 0.25, "Agua dulce", 2, False),
    Acuatico("Dory", "Cirujano azul", 3, 1.0, "Agua dulce", 3, False),
    Acuatico("Tiburon", "Tiburon blanco", 10, 1500, "Agua salada", 15, True)
]


# funcion para calcular el costo mensual del zoologico
def calcular_costo_mantenimiento_mensual(inventario):
    total = 0
    for animal in inventario:
        total += animal.calcular_costo_mantenimiento_diario() * 30  # 30 días
    return total

#función para generar un reporte de salud por tipo de animal
def reporte_salud(inventario):
    reporte = {}
    for animal in inventario:
        tipo = type(animal).__name__
        if tipo not in reporte:
            reporte[tipo] = []
        reporte[tipo].append((animal._estado_salud, animal.edad, animal.peso_kg))
    return reporte

#registramos un chequeo medico para todos los animales
for animal in inventario:
    animal.registrar_chequeo_medico("2025-11-10")

# Calculamos el costo mensual
costo_mensual = calcular_costo_mantenimiento_mensual(inventario)
reporte = reporte_salud(inventario)

#resultados
print(f"costo mensual de mantenimiento del zoologico: ${costo_mensual:.2f}")

print("reporte de salud del zoologico:")
for tipo, datos in reporte.items():
    print(f"{tipo}:")
    for estado, edad, peso in datos:
        print(f"  Estado: {estado}, Edad: {edad}, Peso: {peso}kg")















