# Criando a exceção personalizada
class SaldoInsuficienteError(Exception):
    def __init__(self, mensagem="Saldo insuficiente para realizar esta operação."):
        self.mensagem = mensagem
        super().__init__(self.mensagem)

# Classe da Conta Bancária Simples
class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self.saldo = saldo_inicial

    def sacar(self, valor):
        print(f"\nTentativa de saque de R$ {valor:.2f}... (Saldo atual: R$ {self.saldo:.2f})")
        if valor > self.saldo:
            # Disparando a nossa exceção customizada
            raise SaldoInsuficienteError(f"Erro: Você tentou sacar R$ {valor:.2f}, mas possui apenas R$ {self.saldo:.2f}.")
        
        self.saldo -= valor
        print(f"✅ Saque realizado! Novo saldo: R$ {self.saldo:.2f}")

# Testando o sistema bancário com tratamento do nosso erro customizado
minha_conta = ContaBancaria("Mariana", 500.00)

try:
    minha_conta.sacar(200.00)  # Deve funcionar normalmente
    minha_conta.sacar(400.00)  # Deve estourar o saldo e disparar a exceção
except SaldoInsuficienteError as erro:
    # Capturando e exibindo a mensagem amigável da nossa exceção
    print(f"❌ {erro}")