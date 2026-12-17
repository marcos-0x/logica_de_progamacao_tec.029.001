import os
usuarios = [
        {
        'nome':
        'idade':
        'email':
        'cpf':
        'email:'
        }
]

while True:
    os.system('cls')
    print('1 - cadastrar novo usuário')
    print('2 - sair e exibir lista')
    opcao = input('O que deseja fazer?: ')

    match opcao:
        case '1':
            usuarios['nome'] = input("Informe o nome: ").strip().title()
            usuarios['idade'] = int(input("Informe a idade: "))
            usuarios['email'] = (input("Informe o email: ")).strip().lower()
            usuarios['cpf'] = input("Informe o CPF: ").strip()
            usuarios['telefone'] = input("Informe o telefone: ").strip()
        case '2':
            for usuario in usuarios: 
                for chave, valor in usuario.items():
                    print(f"{chave.capitalize()}: {valor}")
            print(f"\n{'-'*40}\n")
            break
        