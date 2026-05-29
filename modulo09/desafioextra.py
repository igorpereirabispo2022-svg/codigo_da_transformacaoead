class CredenciaisInvalidasError(Exception):
    """Exceção para quando o usuário ou a senha estão incorretos."""
    pass

# Dados cadastrados corretos
USUARIO_CORRETO = "aluno123"
SENHA_CORRETA = "python2026"

tentativas_restantes = 3

print("--- Sistema de Autenticação Segura ---")

while tentativas_restantes > 0:
    try:
        usuario = input("\nUsuário: ").strip()
        senha = input("Senha: ").strip()
        
        # Verificando se os dados conferem
        if usuario != USUARIO_CORRETO or senha != SENHA_CORRETA:
            tentativas_restantes -= 1
            raise CredenciaisInvalidasError(f"Usuário ou senha incorretos! Tentativas restantes: {tentativas_restantes}")
        
        # Se os dados estão corretos:
        print("\n✅ Login efetuado com sucesso! Bem-vindo ao sistema.")
        break

    except CredenciaisInvalidasError as erro:
        print(f"❌ {erro}")
        
        if tentativas_restantes == 0:
            print("\n🚨 Conta bloqueada devido ao excesso de tentativas falhas. Contate o administrador.")