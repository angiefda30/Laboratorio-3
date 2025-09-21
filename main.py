def addmultiplenumbers(numeros):  # Esta función suma los números de una lista
    resultado = 0
    for numb in numeros:
        resultado = resultado + numb
    return resultado


def multiplymultiplenumbers(numeros):  # Esta función multiplica los números de una lista
    resultado = 1
    for numb in numeros:
        resultado = resultado * numb
    return resultado


def isiteven(num):  # Esta función detecta si un número es par o impar
    if isinstance(num, int):  # Solo funciona si es un número entero
        return num % 2 == 0
    return False


def isitaninteger(num):  # Esta función detecta si el valor es un número entero
    return isinstance(num, int)


def main():
    print("Hello learners!")


if __name__ == "__main__":
    main()


