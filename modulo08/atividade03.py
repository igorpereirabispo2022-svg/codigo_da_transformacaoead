class CarroCustomizado:
    def __init__(self, marca, modelo, ano):
        self.marca = marca
        self.modelo = modelo
        self.ano = ano
        
    # Define a representação do objeto em formato de texto (string)
    def __str__(self):
        return f"🚗 {self.marca} {self.modelo} ({self.ano})"

# Testando o método __str__
carro_antigo = CarroCustomizado("Ford", "Mustang", 1969)

# Imprime o objeto diretamente
print(carro_antigo)