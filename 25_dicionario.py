import os

os.system('cls')


usuario = {
    'nome': "Marcos Antonio",
    'idade': 20,
    'email': "marcos@gmail.com",
    'cpf': "123.456.789-12"
}
os.system('cls')
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}")
print(f"Email: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")


"""print(f"Nome: {usuario['nome']}")
print(f"Idade: {usuario['idade']}")
print(f"email: {usuario['email']}")
print(f"cpf: {usuario['cpf']}")

print('=============================')

print(f"Nome: {usuario['nome']}")
print(f"Idade: {usuario['idade']}")
print(f"Profissão: {usuario['profissão']}")

print('=============================')

for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")"""
