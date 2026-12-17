import os
usuarios = {}

while True:
    os.system('cls')
    print('1 - cadastrar novo usuário')
    print('2 - sair e exibir lista')
    opcao = input('O que deseja fazer?: ')

    match opcao:
        case '1':
            usuarios = {
            'nome' = input('Informe seu nome: '),
            'idade' = int(input('Informe sua idade: ')),
            'email' = input('informe seu email: '),
            'cpf' = input('Informe seu cpf: ')
            }
            usuarios.append(usuarios)
        case '2':
            for usuario in usuarios: 
                print(usuarios[nome])
                print(usuarios[idade])
                print(usuarios[email])
                print(usuarios[cpf])
            break
        