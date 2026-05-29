class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True # Todo livro começa disponível

    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"📖 '{self.titulo}' - {self.autor} [{status}]"


class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.catalogo = [] # Lista que guardará os objetos do tipo Livro

    def adicionar_livro(self, livro):
        self.catalogo.append(livro)
        print(f"Livro '{livro.titulo}' adicionado ao catálogo da {self.nome}.")

    def listar_livros(self):
        print(f"\n--- Catálogo da {self.nome} ---")
        if not self.catalogo:
            print("Nenhum livro cadastrado.")
        else:
            for livro in self.catalogo:
                print(livro)

    def emprestar_livro(self, titulo_livro):
        for livro in self.catalogo:
            if livro.titulo.lower() == titulo_livro.lower():
                if livro.disponivel:
                    livro.disponivel = False
                    print(f"✅ Empréstimo do livro '{livro.titulo}' realizado com sucesso!")
                    return
                else:
                    print(f"❌ O livro '{livro.titulo}' já está emprestado.")
                    return
        print(f"❌ O livro '{titulo_livro}' não foi encontrado no sistema.")


# --- Testando o Sistema de Biblioteca ---

# 1. Criando a biblioteca e os livros
minha_biblioteca = Biblioteca("Biblioteca Central")
livro1 = Livro("Dom Casmurro", "Machado de Assis")
livro2 = Livro("O Hobbit", "J.R.R. Tolkien")

# 2. Adicionando livros ao sistema
minha_biblioteca.adicionar_livro(livro1)
minha_biblioteca.adicionar_livro(livro2)

# 3. Listando a situação inicial
minha_biblioteca.listar_livros()

# 4. Simulando empréstimos
print("\n--- Simulando Operações ---")
minha_biblioteca.emprestar_livro("O Hobbit")       # Deve dar sucesso
minha_biblioteca.emprestar_livro("O Hobbit")       # Deve dizer que já está emprestado
minha_biblioteca.emprestar_livro("Harry Potter")   # Não existe no catálogo

# 5. Listando a situação final atualizada
minha_biblioteca.listar_livros()