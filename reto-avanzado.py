"""Crea una clase llamada Calculadora 
que tenga métodos para realizar operaciones matemáticas básicas 
como suma, resta, multiplicación y división.

📌Sobrecarga los operadores +, -, * y / para que
puedan ser utilizados con instancias de la clase Calculadora.

📌Implementa un método llamado generar_operaciones que, 
utilizando un generador (yield), genere todas las operaciones realizadas por la calculadora.

📌Modifica los métodos de la calculadora para aceptar 
argumentos variables (*args y **kwargs) para manejar diferentes casos, 
como sumar varios números o realizar operaciones con parámetros adicionales.

📌Implementa un decorador llamado registrar_operacion que 
registre cada operación realizada por la calculadora en una lista."""

# Decorador para registrar operaciones
def registrar_operacion(func):
    def wrapper(self, *args, **kwargs):
        resultado = func(self, *args, **kwargs)
        operacion = f"{func.__name__}({', '.join(map(str, args))}) = {resultado}"
        self.operaciones.append(operacion)
        return resultado
    return wrapper

# Clase Calculadora
class Calculadora:
    
    def __init__(self):
        self.operaciones = []


#Operaciones matemáticas básicas con decorador

    @registrar_operacion
    def sumar(self, *args):
        return sum(args)

    @registrar_operacion
    def restar(self, a, b):
        return a - b

    @registrar_operacion
    def multiplicar(self, *args):
        resultado = 1
        for num in args:
            resultado *= num
        return resultado

    @registrar_operacion
    def dividir(self, a, b):
        if b == 0:
            raise ValueError("No se puede dividir por cero.")
        return a / b

    # Sobrecarga de operadores
    def __add__(self, other):
        if isinstance(other, (int, float)):
            # Si other es un número, lo sumamos
            return self.sumar(other)
        elif hasattr(other, 'operaciones'):
            # Si other es otra calculadora, sumamos sus resultados
            return self.sumar(len(other.operaciones))
        return NotImplemented

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            # Usamos el último resultado como base o 0 si no hay operaciones
            base = 0
            if self.operaciones:
                # Extraer el último resultado de la última operación
                ultima_op = self.operaciones[-1]
                base = float(ultima_op.split('= ')[-1])
            return self.restar(base, other)
        return NotImplemented

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return self.multiplicar(other)
        return NotImplemented

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            # Usamos el último resultado como dividendo o 1 si no hay operaciones
            base = 1
            if self.operaciones:
                # Extraer el último resultado de la última operación
                ultima_op = self.operaciones[-1]
                base = float(ultima_op.split('= ')[-1])
            return self.dividir(base, other)
        return NotImplemented

    # Generador de operaciones
    def generar_operaciones(self):
        for operacion in self.operaciones:
            yield operacion

# Ejecución del programa
if __name__ == "__main__":
    calc = Calculadora()
    
    # Realizar operaciones básicas
    calc.sumar(1, 2, 3)
    calc.restar(10, 5)
    calc.multiplicar(2, 3, 4)
    calc.dividir(20, 4)
    
    # Mostrar operaciones iniciales
    print("=== Operaciones básicas ===")
    for operacion in calc.generar_operaciones():
        print(operacion)
    
    # Uso de operadores sobrecargados
    print("\n=== Uso de operadores sobrecargados ===")
    print("Suma usando operador +:", calc + 5)
    print("Resta usando operador -:", calc - 3)
    print("Multiplicación usando operador *:", calc * 2)
    print("División usando operador /:", calc / 2)

    # Mostrar historial completo usando generador
    print("\n=== Historial completo de operaciones ===")
    for operacion in calc.generar_operaciones():
        print(operacion)
        