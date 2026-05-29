from datetime import datetime

# Pegando a data e hora atual do sistema
data_atual = datetime.now()

print(f"Data e hora atuais: {data_atual.strftime('%d/%m/%Y %H:%M:%S')}")

# Exemplo prático: Definindo uma data futura (Próximo Ano Novo)
ano_atual = data_atual.year
proximo_ano_novo = datetime(year=ano_atual + 1, month=1, day=1)

# Calculando a diferença entre as datas
diferenca = proximo_ano_novo - data_atual

print(f"Faltam exatamente {diferenca.days} dias para o próximo Ano Novo!")