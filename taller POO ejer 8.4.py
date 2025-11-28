from abc import ABC, abstractmethod
from datetime import datetime
import random


class Entrada(ABC):
    def __init__(self, numero, fecha, hora):
        self.__numero_entrada = numero
        self.__fecha_visita = fecha
        self.__hora_ingreso = hora
        self._servicios_incluidos = []

    # -------- MÉTODO USADO POR TODAS --------
    def registrar_ingreso(self):
        print(f"[✔] Entrada {self.__numero_entrada} registrada a las {self.__hora_ingreso}")

    # -------- MÉTODO PRIVADO DE ENC. --------
    def __aplicar_descuento_promocional(self, precio):
        return precio * 0.9 if random.random() < 0.2 else precio  # 20% de probabilidad

    # -------- MÉTODOS ABSTRACTOS ------------
    @abstractmethod
    def calcular_precio(self): pass

    @abstractmethod
    def validar_entrada(self): pass

    # Método usado por todas las clases para procesar el precio final
    def precio_final(self, precio_base):
        return round(self.__aplicar_descuento_promocional(precio_base), 2)

class EntradaGeneral(Entrada):
    def __init__(self, numero, fecha, hora, adulto=True, incluye_guia=False, dia="Lunes"):
        super().__init__(numero, fecha, hora)
        self.adulto = adulto
        self.guia = incluye_guia
        self.dia = dia

    def calcular_precio(self):
        precio = 10 + (3 if self.guia else 0)
        if self.dia in ["Sábado", "Domingo"]:
            precio += 2
        return self.precio_final(precio)

    def validar_entrada(self):
        return self.adulto


class EntradaInfantil(Entrada):
    def __init__(self, numero, fecha, hora, edad, requiere_adulto):
        super().__init__(numero, fecha, hora)
        self.edad = edad
        self.adulto = requiere_adulto

    def calcular_precio(self):
        return self.precio_final(5)

    def validar_entrada(self):
        return self.edad < 12 and self.adulto


class EntradaEstudiante(Entrada):
    def __init__(self, numero, fecha, hora, carnet, nivel):
        super().__init__(numero, fecha, hora)
        self.carnet = carnet
        self.nivel = nivel

    def calcular_precio(self):
        return self.precio_final(7)

    def validar_entrada(self):
        return bool(self.carnet)


class PaseAnual(Entrada):
    def __init__(self, numero, fecha, hora, fecha_inicio, ingresos, beneficios_extra):
        super().__init__(numero, fecha, hora)
        self.fecha_inicio = fecha_inicio
        self.ingresos = ingresos
        self.beneficios = beneficios_extra

    def calcular_precio(self):
        return self.precio_final(80)

    def validar_entrada(self):
        return self.ingresos < 365


def generar_5_entradas():
    entradas = []

    for i in range(1, 6):
        entradas.append(EntradaGeneral(i, "2025-10-10", "10:00", True, False, "Lunes"))
        entradas.append(EntradaInfantil(i, "2025-10-10", "11:00", 8, True))
        entradas.append(EntradaEstudiante(i, "2025-10-10", "12:00", "STU123", "Universidad"))
        entradas.append(PaseAnual(i, "2025-10-10", "13:00", "2025-01-01", 20, ["Descuentos", "Visitas ilimitadas"]))

    return entradas


def estadisticas(entradas):
    ingresos = sum(e.calcular_precio() for e in entradas)
    total = len(entradas)
    return ingresos, total

entradas = generar_5_entradas()

print("\n=== REGISTRO DE VENTAS ===")
for e in entradas:
    e.registrar_ingreso()
    print(f"- Tipo: {e.__class__.__name__} | Precio: ${e.calcular_precio()} | Válida: {e.validar_entrada()}")

ingresos, total = estadisticas(entradas)

print("\n=== ESTADÍSTICAS ===")
print(f"Total de entradas vendidas: {total}")
print(f"Ingresos generados: ${ingresos}")