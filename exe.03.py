import os
import time

os.system('cls')

nome = input("Informe seu nome: ").strip().title()
idade_minima = 0
filme = ''

while True:
    try:
        idade = int(input("Informe sua idade: "))
        os.system('cls')
        print("Informe uma idade váida")
        break
    except ValueError:
        print("Informe uma idade válida")

while True:
    os.system('cls')

    print("==============FILMES DISPONIVEIS====================")
    print("|1|  - Vingadores Doomsday   - Sala 1 - 18 anos   ||")
    print("|2|  - A fuga das Galinhas   - sala 2 - Livre     ||")
    print("|3|  -        Frozen         - sala 3 - 6 anos    ||")
    print("|4|  -     Harry poter       - sala 4 - 16 anos   ||")
    print("|5|  - O auto da compadecida - sala 5 - 12 anos   ||")
    print("====================================================")
    filme = input('Informe a sala do filme que você quer assistir: ').strip()

    os.system('cls')

    try:
        match filme:
            case '1':
               idade_minima = 18
               filme = 'Vingadores Doomsday'
               sala = '1'
            case '2':
                filme = 'A fuga das galinhas'
                sala = '2'
            case '3':
                idade_minima = 6
                filme = 'Frozen'
                sala = '3'
            case '4':
                idade_minima = 16
                filme = 'Harry Potter'
                sala = '4'
            case '5':
                idade_minima = 12
                filme = 'O Auto da Compadecida'
                sala = '5'
            case _:
                print("Escolha um filme válido")
                time.sleep(2)
                continue
    except:
        print("Não foi possivel escolher um filme")
        continue
    if idade < idade_minima:
        print(f"{nome} não tem idade mínima para o {filme}, escolha um filme permitido")
        time.sleep(2)
        continue
    else:
        print( "======================================================")
        print(f"  O filme escolhido foi {filme} na sala {sala}        ")
        print(f"            Bom filme, {nome}                         ")
        print( "======================================================")
        time.sleep(2)
        break



