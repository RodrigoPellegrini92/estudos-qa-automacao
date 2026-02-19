# sistema.py

def cadastrar_usuario(nome, idade, email):
    if idade < 10:
        return "Erro: Usuário menor de idade"

    if "@" not in email:
        return "Erro: E-mail inválido"

    return "Usuário cadastrado com sucesso!"