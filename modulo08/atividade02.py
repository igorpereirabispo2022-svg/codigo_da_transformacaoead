# Classe CarroEletrico herdando da classe Carro
class CarroEletrico(Carro):
    def __init__(self, marca, modelo, autonomia_bateria):
        # super() chama o construtor da classe pai (Carro)
        super().__init__(marca, modelo)
        self.autonomia_bateria = autonomia_bateria # Atributo exclusivo
        
    # Sobrescrevendo o método exibir_info para incluir o novo atributo
    def exibir_info(self):
        print(f"Carro Elétrico: {self.marca} | Modelo: {self.modelo} | Bateria: {self.autonomia_bateria} km de autonomia")

# Testando a classe CarroEletrico
meu_eletrico = CarroEletrico("BYD", "Seal", 520)
meu_eletrico.exibir_info()