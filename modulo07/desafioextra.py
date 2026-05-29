# Importando os módulos de dentro do pacote "operacoes"
from operacoes import basicas
from operacoes import avancadas

print("--- Projeto Estruturado em Pacotes ---")
print(f"Soma (Módulo Básicas): {basicas.somar(5, 5)}")
print(f"Potência (Módulo Avançadas): {avancadas.calcular_potencia(2, 4)}")