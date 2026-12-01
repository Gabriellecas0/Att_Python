import random
from fila import Fila

def cliente_chegou():
    return random.randint(0, 29) == 0  # Chance de 1 em 30

def obter_tempo_transacao():
    t = random.randint(0, 2)
    if t == 0: return 60      # Saque
    elif t == 1: return 90    # Depósito
    else: return 120          # Pagamento

def simular_atendimento():
    TEMPO_EXPEDIENTE = 14400  # 4 horas em segundos
    cronometro = 0
    fila_banco = Fila()
    guiches = [0, 0, 0]       # 3 guichês
    
    total_clientes = 0
    tempo_total_espera = 0
    
    while cronometro < TEMPO_EXPEDIENTE or not fila_banco.vazia() or any(g > 0 for g in guiches):
        # Chegada de cliente
        if cronometro < TEMPO_EXPEDIENTE and cliente_chegou():
            fila_banco.enfileirar(cronometro)
            total_clientes += 1
            
        # Atendimento nos guichês livres
        for i in range(3):
            if guiches[i] == 0 and not fila_banco.vazia():
                chegada = fila_banco.desenfileirar()
                espera = cronometro - chegada
                tempo_total_espera += espera
                guiches[i] = obter_tempo_transacao()
                
        # Atualiza tempo dos guichês
        for i in range(3):
            if guiches[i] > 0:
                guiches[i] -= 1
                
        cronometro += 1
        
    media_espera_minutos = (tempo_total_espera / total_clientes / 60) if total_clientes > 0 else 0
    return total_clientes, media_espera_minutos