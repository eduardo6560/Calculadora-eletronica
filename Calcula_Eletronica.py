#Calculadora eletrônica: Calcula lei de Ohm, resistor para LED, divisor de tensão e código de cores.

def ler_positivo(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor > 0:
                return valor
            print("Digite um valor maior que zero.")
        except ValueError:
            print("Isso não é um número.")

#Calcula Lei de Ohm:

#tensão (V, em volts — V)
def calcular_tensao(r, i):
    v = r * i
    return v

#Corrente (I, em amperes — A)
def calcular_corrente(v, r):
    i = v / r
    return i

#Resistência (R, em ohms — Ω)
def calcular_resistencia(v, i):
    r = v / i
    return r

#resistor para LED:

def resistor_para_LED():
    #tensão do LED
    V_LED = ler_positivo("Digite a tensão do LED (em volts): ")
    #corrente do LED
    I_LED = ler_positivo("Digite a corrente do LED (em mA): ") / 1000
    #tensão da fonte
    V_FONTE = ler_positivo("Digite a tensão da fonte (em volts): ")
    #cálculo da resistência

    if V_FONTE <= V_LED:
        print("A tensão da fonte precisa ser maior que a do LED.")
        return
    else:
        R = (V_FONTE - V_LED) / I_LED
        print(f"A resistência necessária é: {R:.2f} ohms")
        return R

#divisor de tensão:

def divisor_de_tensao():
    #tensão de entrada
    V_IN = ler_positivo("Digite a tensão de entrada (em volts): ")

    #resistência R1
    R1 = ler_positivo("Digite o valor da resistência R1 (em ohms): ")

    #resistência R2
    R2 = ler_positivo("Digite o valor da resistência R2 (em ohms): ")
    #cálculo da tensão de saída
    V_OUT = V_IN * (R2 / (R1 + R2))
    print(f"A tensão de saída é: {V_OUT:.2f} volts")
    return V_OUT

#código de cores:

from cores_para_resistores import codigo_de_cores

continuar = True
while continuar:

    #opções do menu principal:
    print("Escolha uma opção:")
    print("0 - Sair")
    print("1 - Calcula Lei de Ohm")
    print("2 - Calcula resistor para LED")
    print("3 - Calcula divisor de tensão")
    print("4 - Calcula código de cores")
    opcao = input("Digite o número da opção desejada: ")
    if opcao == "0":
        continuar = False
        print("Encerrando a calculadora eletrônica. Até logo!")
    elif opcao == "1":
        print("Escolha uma opção:")
        print("1 - Tensão")
        print("2 - Corrente")
        print("3 - Resistência")
        opcao = input("Digite o número da opção desejada: ")
        if opcao == "1":
            r = ler_positivo("Digite a resistência (em ohms): ")
            i = ler_positivo("Digite a corrente (em amperes): ")
            v = calcular_tensao(r, i)
            print(f"A tensão é: {v:.2f} volts")
        elif opcao == "2":
            v = ler_positivo("Digite a tensão (em volts): ")
            r = ler_positivo("Digite a resistência (em ohms): ")
            i = calcular_corrente(v, r)
            print(f"A corrente é: {i * 1000:.2f} mA")
        elif opcao == "3":
            v = ler_positivo("Digite a tensão (em volts): ")
            i = ler_positivo("Digite a corrente (em amperes): ")
            r = calcular_resistencia(v, i)
            print(f"A resistência é: {r:.2f} ohms")
        else:
            print("Opção inválida. Tente novamente.")
    elif opcao == "2":
        resistor_para_LED()
    elif opcao == "3":
        divisor_de_tensao()
    elif opcao == "4":
        codigo_de_cores()
    else:
        print("Opção inválida. Tente novamente.")

    print("Deseja realizar outra operação? (s/n)")
    resposta = input().strip().lower()
    if resposta == "n":
        continuar = False
        print("Encerrando a calculadora eletrônica. Até logo!")
    elif resposta == "s":
        print("Reiniciando a calculadora eletrônica...")
    else:
        print("Opção inválida. Encerrando a calculadora eletrônica.")
        continuar = False
