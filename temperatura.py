# Decidi usar While True nessa estrutura de repetição porque depois de estudar
# verifiquei que enquanto for verdadeiro esse valor de entrada ele vai fazer o loop
# como precisamos de várias entradas por dia, logo esse sistema atende. coloquei
# um if com a variável de entrada e um break para parar o ciclo. A variável temp
# recebe o valor de entrada e veriffica a condição: maior que 80°C  emite o alerta.
# printei a variável temp no terminal.

while True:
    entrada = input("Digite a temperatura ou 'sair' para encerrar: ")
    if entrada == "sair":
        break
    temp = float(entrada)
    if temp > 80:
        print(f"Alerta, resfriamento ativado! Temperatura: {temp}°C")
    else:
        print(f"Temperatura normal: {temp}°C")