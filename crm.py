
# Classe base (representa uma pessoa no sistema)
class Pessoa:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def exibir_informacoes(self):
        return f"Nome: {self.nome}, E-mail: {self.email}"


# Classe Cliente herda de Pessoa
class Cliente(Pessoa):
    def __init__(self, nome, email, telefone):
        super().__init__(nome, email)
        self.telefone = telefone
        self.historico_compras = []
        self.interacoes = []

    def registrar_interacao(self, descricao):
        self.interacoes.append(descricao)

    def adicionar_compra(self, valor, produto):
        self.historico_compras.append({"produto": produto, "valor": valor})

    def total_gasto(self):
        return sum(c["valor"] for c in self.historico_compras)

    def exibir_informacoes(self):
        base = super().exibir_informacoes()
        return f"{base}, Telefone: {self.telefone}, Total Gasto: R${self.total_gasto():.2f}"


# Classe Vendedor (herda de Pessoa)
class Vendedor(Pessoa):
    def __init__(self, nome, email, id_vendedor):
        super().__init__(nome, email)
        self.id_vendedor = id_vendedor
        self.clientes = []

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def listar_clientes(self):
        for c in self.clientes:
            print(f"- {c.nome} ({c.email})")

    def exibir_informacoes(self):
        base = super().exibir_informacoes()
        return f"{base}, ID: {self.id_vendedor}, Clientes Atendidos: {len(self.clientes)}"


# Classe CRM (composição: contém vendedores e clientes)
class CRM:
    def __init__(self):
        self.vendedores = []
        self.clientes = []

    def cadastrar_vendedor(self, vendedor):
        self.vendedores.append(vendedor)

    def cadastrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def buscar_cliente(self, nome):
        for c in self.clientes:
            if c.nome.lower() == nome.lower():
                return c
        return None

    def exibir_relatorio(self):
        print("=== RELATÓRIO DE CLIENTES ===")
        for cliente in self.clientes:
            print(cliente.exibir_informacoes())
        print("\n=== RELATÓRIO DE VENDEDORES ===")
        for vendedor in self.vendedores:
            print(vendedor.exibir_informacoes())


#Exemplo
if __name__ == "__main__":
    crm = CRM()

    vendedor1 = Vendedor("Ana Souza", "ana@empresa.com", "V001")
    cliente1 = Cliente("Carlos Silva", "carlos@email.com", "99999-9999")

    crm.cadastrar_vendedor(vendedor1)
    crm.cadastrar_cliente(cliente1)

    vendedor1.adicionar_cliente(cliente1)
    cliente1.adicionar_compra(250.00, "Notebook")
    cliente1.adicionar_compra(80.00, "Mouse")

    cliente1.registrar_interacao("Cliente pediu suporte técnico.")
    cliente1.registrar_interacao("Cliente interessado em novo modelo de notebook.")

    crm.exibir_relatorio()
