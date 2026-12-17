import os


usuario = {}

os.system("cls")
usuario['nome'] = input("Informe o nome: ").strip().title()
usuario['idade'] = int(input("Informe a idade: "))
usuario['email'] = (input("Informe o email: ")).strip().lower()
usuario['cpf'] = input("Informe o CPF: ").strip()
usuario['telefone'] = input("Informe o telefone: ").strip()

for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")