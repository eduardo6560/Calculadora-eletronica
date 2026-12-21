
def codigo_de_cores():
    cores = {
        "preto": 0, "marrom": 1, "vermelho": 2, "laranja": 3, "amarelo": 4,
        "verde": 5, "azul": 6, "violeta": 7, "cinza": 8, "branco": 9
    }
    tolerancias = {
        "marrom": 1, "vermelho": 2, "verde": 0.5, "azul": 0.25,
        "violeta": 0.1, "dourado": 5, "prata": 10
    }
    coeficientes = {
        "preto": 250, "marrom": 100, "vermelho": 50, "laranja": 15,
        "amarelo": 25, "verde": 20, "azul": 10, "violeta": 5, "cinza": 1
    }

    quantidade = input("Quantas faixas (3, 4, 5 ou 6)? ").strip()
    if quantidade not in ("3", "4", "5", "6"):
        print("Quantidade inválida.")
        return
    quantidade = int(quantidade)

    faixas = []
    for n in range(quantidade):
        faixas.append(input(f"Digite a cor da faixa {n + 1}: ").strip().lower())

    # 3 e 4 faixas têm 2 dígitos; 5 e 6 têm 3
    digitos = 2 if quantidade <= 4 else 3

    numero = 0
    for cor in faixas[:digitos]:
        if cor not in cores:
            print(f"Cor inválida: {cor}")
            return
        numero = numero * 10 + cores[cor]

    multiplicadores = {cor: 10 ** v for cor, v in cores.items()}
    multiplicadores["dourado"] = 0.1
    multiplicadores["prata"] = 0.01

    cor = faixas[digitos]
    if cor not in multiplicadores:
        print(f"Multiplicador inválido: {cor}")
        return
    valor = round(numero * multiplicadores[cor], 2)

    tolerancia = 20  # padrão para 3 faixas
    if quantidade >= 4:
        cor = faixas[digitos + 1]
        if cor not in tolerancias:
            print(f"Tolerância inválida: {cor}")
            return
        tolerancia = tolerancias[cor]

    if quantidade == 6:
        cor = faixas[5]
        if cor not in coeficientes:
            print(f"Coeficiente inválido: {cor}")
            return

    print(f"Resistência: {valor} ohms ± {tolerancia}%")
    if quantidade == 6:
        print(f"Coeficiente de temperatura: {coeficientes[faixas[5]]} ppm/K")
    return valor