# test_sistema.py

import pytest
from sistema import cadastrar_usuario

# Cenário 1: Cadastro deve funcionar
def test_deve_cadastrar_usuario_valido():
    resultado = cadastrar_usuario("Rodrigo", 33, "rodrigo@email.com")
    assert resultado == "Usuário cadastrado com sucesso!"

# Cenário 2: Não deve aceitar menor de idade
def test_nao_deve_cadastrar_menor_de_idade():
    resultado = cadastrar_usuario("Enzo", 10, "enzo@email.com")
    assert resultado == "Erro: Usuário menor de idade"

# Cenário 3: Não deve aceitar e-mail sem @
def test_nao_deve_cadastrar_email_invalido():
    resultado = cadastrar_usuario("Rodrigo", 32, "rodrigoemail.com")
    assert resultado == "Erro: E-mail inválido"