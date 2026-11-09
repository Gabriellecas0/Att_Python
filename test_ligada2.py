from lista_ligada2 import ListaLigada
import pytest


@pytest.fixture
def lista():
    lista = ListaLigada()
    lista.inserir_inicio(10)
    lista.inserir_inicio(20)
    lista.inserir_inicio(30)
    lista.inserir_inicio(40)
    return lista


def test_exibir_lista(lista):
    assert str(lista) == "40 -> 30 -> 20 -> 10 -> null"


def test_inserir_inicio(lista):
    lista.inserir_inicio(1)
    assert lista.primeiro.item == 1
    assert str(lista) == "1 -> 40 -> 30 -> 20 -> 10 -> null"


def test_pesquisar():
    lista = ListaLigada()
    lista.adicionar(5)
    lista.adicionar(15)
    assert lista.pesquisar(15) is True
    assert lista.pesquisar(99) is False


def test_obter():
    lista = ListaLigada()
    lista.adicionar(100)
    lista.adicionar(200)
    assert lista.obter(0) == 100
    assert lista.obter(1) == 200
    assert lista.obter(5) is None


def test_inserir():
    lista = ListaLigada()
    lista.adicionar(10)
    lista.adicionar(30)
    assert lista.inserir(1, 20) is True
    assert str(lista) == "10 -> 20 -> 30 -> null"
    assert lista.tamanho == 3


def test_remover_inicio(lista):
    
    removido = lista.remover_inicio()
    assert removido == 40
    assert str(lista) == "30 -> 20 -> 10 -> null"


def test_remover_por_indice():
    lista = ListaLigada()
    lista.adicionar(10)
    lista.adicionar(20)
    lista.adicionar(30)
    
    
    assert lista.remover(1) is True
    assert str(lista) == "10 -> 30 -> null"


def test_remover_por_item():
    lista = ListaLigada()
    lista.adicionar(10)
    lista.adicionar(20)
    lista.adicionar(30)
    
  
    assert lista.remover_item(20) is True
    assert str(lista) == "10 -> 30 -> null"