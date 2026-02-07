def calculadora(numero1, numero2, operacion):
    if not isinstance(numero1, (int, float)) or not isinstance(numero2, (int, float)):
        raise ValueError("Ambos argumentos deben ser números")

    if operacion == "sumar":
        return numero1 + numero2
    elif operacion == "restar":
        return numero1 - numero2
    elif operacion == "multiplicar":
        return numero1 * numero2
    elif operacion == "dividir":
        if numero2 == 0:
            raise ValueError("No se puede dividir entre cero")
        return numero1 / numero2
    else:
        raise ValueError("Operación no válida")





