from no import No

class ListaLigada:

    def __init__(self):
        self.primeiro: No = None
        self.tamanho = 0


    def inserir_inicio(self, item):
        """
            Custo: O(1) -  pois mexe apenas na referência do primeiro elemento.
        """
        novo_no = No(item)
        novo_no.proximo = self.primeiro
        self.primeiro = novo_no
        self.tamanho += 1


    def exibir(self):
        """ Exibe os itens da lista 
            Custo: O(n) -  pois precisa percorrer todos os 'n' elementos 
            da lista para montar a string.
        """
        no_atual = self.primeiro
        texto = ""

        while no_atual:
            texto += f"{no_atual.item} -> "
            no_atual = no_atual.proximo

        return texto + "null"


    def __str__(self):
        return self.exibir()


    def adicionar(self, item):
        """ Adiciona no fim da lista 
            Custo: O(n) -  pois precisa percorrer toda a lista até encontrar o último nó.
        """
        novo_no = No(item)
        if self.primeiro is None:
            self.primeiro = novo_no
        else:
            atual = self.primeiro
            while atual.proximo:
                atual = atual.proximo
            atual.proximo = novo_no
        self.tamanho += 1


    def pesquisar(self, item):
        """ Retorna True caso o item procurado exista na lista e
        False, em caso contrário. 
            Custo: O(n) - pois no pior caso precisa verificar todos os elementos até o final.
        """
        atual = self.primeiro
        while atual:
            if atual.item == item:
                return True
            atual = atual.proximo
        return False


    def obter(self, posicao):
        """ Retorna o item guardado em uma determinada posição da lista.
        Caso a posição não exista na lista, retorna None. 
            Custo: O(n) - pois precisa caminhar pela lista nó por nó até chegar na posição desejada.
        """
        if posicao < 0 or posicao >= self.tamanho:
            return None
        
        atual = self.primeiro
        contador = 0
        while atual:
            if contador == posicao:
                return atual.item
            atual = atual.proximo
            contador += 1
        return None


    def inserir(self, posicao, item):
        """ Adiciona um item em uma posição da lista
        empurrando os demais itens para o fim da lista.
        Se a posição não é válida, retorna False. 
            Custo: O(n) - pois precisa avançar até a posição anterior ao ponto de inserção.
        """
        if posicao < 0 or posicao > self.tamanho:
            return False
            
        if posicao == 0:
            self.inserir_inicio(item)
            return True
            
        atual = self.primeiro
        contador = 0
        while contador < posicao - 1:
            atual = atual.proximo
            contador += 1
            
        novo_no = No(item)
        novo_no.proximo = atual.proximo
        atual.proximo = novo_no
        self.tamanho += 1
        return True


    def remover_inicio(self):
        """ Remove o primeiro item da lista e o retorna 
            Custo: O(1) - pois apenas altera o ponteiro do primeiro elemento.
        """
        if self.primeiro is None:
            return None
            
        item_removido = self.primeiro.item
        self.primeiro = self.primeiro.proximo
        self.tamanho -= 1
        return item_removido        


    def remover(self, posicao):
        """ Remove um item de uma posição da lista
        e puxa os demais itens para o início da lista.
        Ao final, retorna True. Caso a posição não exista na lista, retorna False. 
            Custo: O(n) - pois precisa percorrer a lista até a posição anterior ao elemento removido.
        """
        if posicao < 0 or posicao >= self.tamanho:
            return False
            
        if posicao == 0:
            self.remover_inicio()
            return True
            
        atual = self.primeiro
        contador = 0
        while contador < posicao - 1:
            atual = atual.proximo
            contador += 1
            
        atual.proximo = atual.proximo.proximo
        self.tamanho -= 1
        return True


    def remover_item(self, item):
        """ Remove um item existente na lista e retorna True.
        Caso o item não seja encontrado, retorna False. 
            Custo: O(n) - pois no pior caso precisa buscar o item por toda a extensão da lista.
        """
        if self.primeiro is None:
            return False
            
        if self.primeiro.item == item:
            self.remover_inicio()
            return True
            
        atual = self.primeiro
        while atual.proximo:
            if atual.proximo.item == item:
                atual.proximo = atual.proximo.proximo
                self.tamanho -= 1
                return True
            atual = atual.proximo
            
        return False