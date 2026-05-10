# Primeiro criei as variáveis para atender as regras
# Iniciei as variáveis com valor falso, porque ao aplicar o if para verificar
# usei funções para cada um, como: isupper (verifica maiúscula em cada caracter)
# islower (verifica minúscula), isdigit (verifica número) e para caracter especial
# usei o NOT isalpha (verifica o alfabeto na string) AND NOT isdigit (verifica número)
# a condição é caso não tenha letra e número = caracter especial.
# Usei um for para percorrer já que sabemos o limite de varáveis verificáveis. Ao
# verificar retorna True.
# Usei o .append para adicionar um item ao final da lista. Len é o comprimento e 
# o if NOT foi para verificar se continha caracter de todos os tipos.
# requisitos_ausentes é uma função, onde adidionei a variável item que guardou os
# valores das outras variáveis.

senha = input("Digite a sua senha: ")

maiuscula = False
minuscula = False
numero = False
especial = False
requisitos_ausentes = []

for i in senha:
    if i.isupper():
        maiuscula = True
    if i.islower():
        minuscula = True
    if i.isdigit():
        numero = True
    if not i.isalpha() and not i.isdigit():
        especial = True

if len(senha) < 8:
    requisitos_ausentes.append("Mínimo de 8 caracteres")
if not maiuscula:
    requisitos_ausentes.append("Falta(m) Letra(s) maiúscula(s)")
if not minuscula:
    requisitos_ausentes.append("Falta(m) Letra(s) minúscula(s)")
if not numero:
    requisitos_ausentes.append("Falta(m) Número(s)")
if not especial:
    requisitos_ausentes.append("Falta(m) Caractere especial")

if requisitos_ausentes:
    for item in requisitos_ausentes:
        print(item)
else:
    print("Senha forte!")