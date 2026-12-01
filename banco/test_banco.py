from banco import simular_atendimento

def test_simulacao_banco():
    total, media = simular_atendimento()
    assert total >= 0
    assert isinstance(media, (int, float))