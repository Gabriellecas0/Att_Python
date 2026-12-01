from listaligada import ListaLigada  

class Fila:
    def __init__(self):
        self._elementos = ListaLigada()

    def enfileirar(self, item):
        self._elementos.adicionar(item)

    def desenfileirar(self):
        if self.vazia():
            return None
        return self._elementos.remover_inicio()

    def primeiro(self):
        if self.vazia():
            return None
        return self._elementos.primeiro.item

    def vazia(self):
        return self._elementos.vazia()

    def tamanho(self):
        return self._elementos.tamanho

    def __str__(self):
        return str(self._elementos)