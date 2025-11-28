from abc import ABC, abstractmethod



#  PRIMERA CLASE ABSTRACTA HABITAT

class Habitat(ABC):
    def __init__(self, codigo, tamaño_m2, capacidad_maxima):
        self.__codigo = codigo
        self.__tamaño_m2 = tamaño_m2
        self.__capacidad_maxima = capacidad_maxima
        self._animales_alojados = []


    def __verificar_capacidad(self):
        return len(self._animales_alojados) < self.__capacidad_maxima


    def agregar_animal(self, animal):
        if not self.__verificar_capacidad():
            print(f" No se puede agregar {animal}: capacidad excedida.")
            return

        if not self.es_animal_compatible(animal):
            print(f" El animal {animal} NO es compatible con este hábitat.")
            return

        self._animales_alojados.append(animal)
        print(f"✔ Animal {animal} agregado correctamente.")

    # método que las clases hijas pueden sobrescribir
    def es_animal_compatible(self, animal):
        return True

    @abstractmethod
    def calcular_costo_mantenimiento(self):
        pass

    @abstractmethod
    def verificar_condiciones_optimas(self):
        pass



#  CLASE RECINTO TERRESTRE

class RecintoTerrestre(Habitat):
    def __init__(self, codigo, tamaño_m2, capacidad_maxima, tipo_vegetacion, refugios, temperatura_promedio):
        super().__init__(codigo, tamaño_m2, capacidad_maxima)
        self.tipo_vegetacion = tipo_vegetacion
        self.refugios = refugios
        self.temperatura_promedio = temperatura_promedio

    def calcular_costo_mantenimiento(self):
        return 300  # costo medio

    def verificar_condiciones_optimas(self):
        return 18 <= self.temperatura_promedio <= 30

    def es_animal_compatible(self, animal):
        return animal in ["tigre", "leon", "elefante", "caballo"]


#   CLASE AVIARIO

class Aviario(Habitat):
    def __init__(self, codigo, tamaño_m2, capacidad_maxima, altura_m, tipo_malla, perchas, nidos):
        super().__init__(codigo, tamaño_m2, capacidad_maxima)
        self.altura_m = altura_m
        self.tipo_malla = tipo_malla
        self.perchas = perchas
        self.nidos = nidos

    def calcular_costo_mantenimiento(self):
        return 150

    def verificar_condiciones_optimas(self):
        return self.altura_m >= 4

    def es_animal_compatible(self, animal):
        return animal in ["loro", "aguila", "condor"]


#  CLASE ACUARIO

class Acuario(Habitat):
    def __init__(self, codigo, tamaño_m2, capacidad_maxima, volumen_litros, sistema_filtracion, temperatura_agua):
        super().__init__(codigo, tamaño_m2, capacidad_maxima)
        self.volumen_litros = volumen_litros
        self.sistema_filtracion = sistema_filtracion
        self.temperatura_agua = temperatura_agua

    def calcular_costo_mantenimiento(self):
        return 600

    def verificar_condiciones_optimas(self):
        return 20 <= self.temperatura_agua <= 26

    def es_animal_compatible(self, animal):
        return animal in ["tiburon", "pez_payaso", "manta"]


#   CLASE HABITAT MIXTO

class HabitatMixto(Habitat):
    def __init__(self, codigo, tamaño_m2, capacidad_maxima, zona_terrestre, zona_acuatica, zona_transicion):
        super().__init__(codigo, tamaño_m2, capacidad_maxima)
        self.zona_terrestre = zona_terrestre
        self.zona_acuatica = zona_acuatica
        self.zona_transicion = zona_transicion

    def calcular_costo_mantenimiento(self):
        return 1000

    def verificar_condiciones_optimas(self):
        return self.zona_terrestre and self.zona_acuatica

    def es_animal_compatible(self, animal):
        return animal in ["cocodrilo", "hipopotamo"]


#   CREACIÓN DE HABITATS


t1 = RecintoTerrestre("T1", 500, 3, "selva", 2, 25)
t2 = RecintoTerrestre("T2", 400, 2, "sabanas", 1, 28)

a1 = Aviario("A1", 200, 5, 5, "fina", 10, 4)
a2 = Aviario("A2", 150, 4, 6, "reforzada", 8, 3)

acu1 = Acuario("AC1", 300, 10, 20000, "premium", 24)
acu2 = Acuario("AC2", 250, 8, 15000, "básico", 23)

m1 = HabitatMixto("M1", 800, 4, True, True, True)
m2 = HabitatMixto("M2", 750, 3, True, True, False)


#   AGREGAR ANIMALES

t1.agregar_animal("tigre")
t1.agregar_animal("elefante")

a1.agregar_animal("loro")
a1.agregar_animal("condor")

acu1.agregar_animal("tiburon")
acu1.agregar_animal("pez_payaso")

m1.agregar_animal("hipopotamo")

# ------------------------------
# MENSAJES DE RESULTADOS EN TERMINAL
# ------------------------------
print("Costo T1:", t1.calcular_costo_mantenimiento())
print("Condiciones T1:", t1.verificar_condiciones_optimas())

print("Costo AC1:", acu1.calcular_costo_mantenimiento())
print("Condiciones AC1:", acu1.verificar_condiciones_optimas())

