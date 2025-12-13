class OperadorInvalido(Exception):
    pass

expresion = input("Ingrese operación (ej: 10 / 2): ")

try:
    num1, operador, num2 = expresion.split()
    num1 = float(num1)
    num2 = float(num2)

    if operador == "+":
        print(num1 + num2)
    elif operador == "-":
        print(num1 - num2)
    elif operador == "*":
        print(num1 * num2)
    elif operador == "/":
        if num2 == 0:
            raise ZeroDivisionError
        print(num1 / num2)
    else:
        raise OperadorInvalido("Operador inválido")

except ValueError:
    print("Valores inválidos")
except ZeroDivisionError:
    print("No se puede dividir entre cero")
except OperadorInvalido as e:
    print(e)
