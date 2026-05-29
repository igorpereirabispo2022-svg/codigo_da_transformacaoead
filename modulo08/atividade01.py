class Carro:
    # Construtor da classe para inicializar os atributos
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        
    # Método para exibir as informações do veículo
    def exibir_info(self):
        print(f"Carro: {self.marca} | Modelo: {self.modelo}")

# Testando a classe Carro
meu_carro = Carro("Toyota", "Corolla")
meu_carro.exibir_info()