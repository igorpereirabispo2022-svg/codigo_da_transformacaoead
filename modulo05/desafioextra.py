# Banco de dados simulado com dicionário (Chave: usuário / Valor: senha)
usuarios_cadastrados = {
    "admin": "12345",
    "mariana": "python@2026",
    "joao": "senhaSegura"
}

# Função responsável apenas por validar as credenciais
def validar_login(usuario, senha):
    # Verifica se o usuário existe no dicionário e se a senha está correta
    if usuario in usuarios_cadastrados and usuarios_cadastrados[usuario] == senha:
        return True
    return False

# Interface do sistema de login
print("--- SISTEMA DE LOGIN ---")
user_input = input("Digite o usuário: ").strip()
password_input = input("Digite a senha: ").strip()

# Chamando a função dentro de um teste condicional
if validar_login(user_input, password_input):
    print(f"\n✅ Acesso concedido! Bem-vindo de volta, {user_input}.")
else:
    print("\n❌ Acesso negado! Usuário ou senha incorretos.")