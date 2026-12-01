from labirinto import criar_labirinto, resolver_labirinto

def test_criacao_labirinto():
    lab = criar_labirinto(15)
    assert len(lab) == 15
    assert lab[0][0] == 'parede'  # Borda superior/esquerda
    assert lab[1][1] == 'livre'   # Início do rato

def test_resolucao_labirinto():
    # Garante que roda e retorna um booleano válido
    lab = criar_labirinto(15)
    resultado = resolver_labirinto(lab)
    assert isinstance(resultado, bool)