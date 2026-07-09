from No import No

class Lista:
    def __init__(self):
        self.inicio = None
        self.fim = None

    def add(self, valor):
        novo = No(valor)
        if self.inicio is None:
            self.inicio = self.fim = novo
        else:
            self.fim.prox = novo
            novo.ant = self.fim
            self.fim = novo
        print(f"Endereço '{valor}' adicionado.")

    def remover(self, valor):
        atual = self.inicio
        while atual:
            if atual.dado == valor:
                if atual.ant: atual.ant.prox = atual.prox
                else: self.inicio = atual.prox
                
                if atual.prox: atual.prox.ant = atual.ant
                else: self.fim = atual.ant
                print(f"'{valor}' removido!")
                return
            atual = atual.prox
        print(f"'{valor}' não encontrado!")

    def imprimir(self):
        aux = self.inicio
        print("\n--- Lista (Ordem de Chegada) ---")
        while aux:
            print(aux.dado, end=" -> ")
            aux = aux.prox
        print("None")

    def imprimirReverso(self):
        aux = self.fim
        print("\n--- Lista (Ordem Reversa) ---")
        while aux:
            print(aux.dado, end=" -> ")
            aux = aux.ant
        print("None")