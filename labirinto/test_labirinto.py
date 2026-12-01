from lab import criar_labirinto, resolver_labirinto

def test_criacao_labirinto():
    lab = criar_labirinto(15)
    assert len(lab) == 15
    assert lab[0][0] == 'parede'  
    assert lab[1][1] == 'livre'  

def test_resolucao_labirinto():
    lab = criar_labirinto(15)
    resultado = resolver_labirinto(lab)
    assert resultado is True or resultado is False