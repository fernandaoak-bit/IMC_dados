def calcular_imc(peso, altura):
    """Peso em kg, altura em metros."""
    return peso / (altura ** 2)


def classificar_imc(imc):
    """Classificação segundo a tabela da OMS para adultos."""
    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    elif imc < 35:
        return "Obesidade grau I"
    elif imc < 40:
        return "Obesidade grau II"
    else:
        return "Obesidade grau III"
