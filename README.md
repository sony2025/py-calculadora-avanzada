# Calculadora Avanzada en Python 🧮

## Descripción
Este proyecto implementa una calculadora avanzada en Python que demuestra conceptos importantes como:
- ✨ Decoradores
- 🔄 Generadores (yield)
- ⚡ Sobrecarga de operadores
- 📝 Argumentos variables (*args, **kwargs)

## Características

### 🎯 Operaciones Básicas
- ➕ Suma con múltiples argumentos
- ➖ Resta entre dos números
- ✖️ Multiplicación con múltiples argumentos
- ➗ División con validación de división por cero

### 🔧 Funcionalidades Avanzadas
- **Decorador `registrar_operacion`**: Registra automáticamente cada operación realizada
- **Sobrecarga de operadores**: Permite usar +, -, *, / directamente con instancias de la clase
- **Generador de operaciones**: Utiliza `yield` para iterar eficientemente sobre el historial
- **Argumentos variables**: Métodos flexibles que aceptan múltiples parámetros

## 🚀 Uso

```python
# Crear instancia de la calculadora
calc = Calculadora()

# Operaciones básicas
calc.sumar(1, 2, 3)        # Suma múltiples números
calc.restar(10, 5)         # Resta dos números
calc.multiplicar(2, 3, 4)  # Multiplica múltiples números
calc.dividir(20, 4)        # Divide dos números

# Uso de operadores sobrecargados
resultado1 = calc + 5      # Suma usando operador +
resultado2 = calc - 3      # Resta usando operador -
resultado3 = calc * 2      # Multiplicación usando operador *
resultado4 = calc / 2      # División usando operador /

# Ver historial de operaciones usando generador
for operacion in calc.generar_operaciones():
    print(operacion)
```

## 🏃‍♂️ Ejecutar el Programa

```bash
python3 reto-avanzado.py
```

## 📋 Salida Esperada

```
=== Operaciones básicas ===
sumar(1, 2, 3) = 6
restar(10, 5) = 5
multiplicar(2, 3, 4) = 24
dividir(20, 4) = 5.0

=== Uso de operadores sobrecargados ===
Suma usando operador +: 5
Resta usando operador -: 2.0
Multiplicación usando operador *: 2
División usando operador /: 1.0

=== Historial completo de operaciones ===
sumar(1, 2, 3) = 6
restar(10, 5) = 5
multiplicar(2, 3, 4) = 24
dividir(20, 4) = 5.0
sumar(5) = 5
restar(5.0, 3) = 2.0
multiplicar(2) = 2
dividir(2.0, 2) = 1.0
```

## 🛠️ Tecnologías Utilizadas
- Python 3.x
- Programación Orientada a Objetos
- Decoradores
- Generadores
- Sobrecarga de operadores

## 👨‍💻 Autor
Reto avanzado de Python - Calculadora con funcionalidades avanzadas

---
*Este proyecto demuestra el uso de conceptos avanzados de Python en un ejemplo práctico y educativo.*