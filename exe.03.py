import os
import time
nome = input("Informe seu nome: ")
idade = int(input("Informe sua idade: "))
while True:
    os.system('cls')

    print("=============FILMES DISPONIVEIS=============")
    print("1 - Vingadores Doomsday - sala 1")
    print("Não recomendado para menores de 18 anos")
    print("2 - A fuga das Galinhas - sala 2")
    print("Livre para todos os publicos ")
    print("3 - Frozen - sala 3")
    print("Não recomendado para menores de 6 anos")
    print("4 - Harry poter - sala 4")
    print("Não recomendado para menores de 16 anos")
    print(" 5 - O auto da compadecida - sala 5")
    print("Não recomendado para menores de 12 anos")
    filme = input('Informe qual filme você quer assistir: ')

    os.system('cls')

    try:
        os.system('cls')
        match filme:
            case '1':
               if idade >= 18:
                   print("O filme escolhido é Vingadores Doomsday na sala 1")
                   time.sleep(1)
                   break
               else:
                 print("Não tem idade minima para ver o filme")
                 time.sleep(2)
                 os.system('cls')
                 continue
            case '2':
                if idade > 0:
                    print("O filme escolhido foi a fuga das galinhas na sala 2")
                    time.sleep(1)
                else:
                    print("Não foi possivel escolher o filme")
                    time.sleep(1)
                    continue
            case '3':
                if idade >= 6:
                    print("O filme escolhido foi Frozen na sala 3")
                else: 
                    print("Não tem idade minima para ver o filme")
                    time.sleep(1)
                    continue
            case '4':
                if idade >= 16:
                    print("O filme escolhido é Harry Potter na sala 4") 
                    time.sleep(1)
                    break
                else:
                    print("Não tem idade mínima para ver o filme")
                    time.sleep(1)
                    continue
            case '5':
                if idade >= 12:
                    print("O filme escolhido foi o Auto da Compadecida na sala 5")
                else:
                    print("Não tem idade mínima para ver o filme")
                    time.sleep(1)
                    continue
            case _:
                print("Opção invalida")
    except Exception as e:
        print("Não foi possivel escolher o Filme. {e}")
        continue




