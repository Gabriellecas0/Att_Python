import random
from fila import Fila

def cliente_chegou():
    return random.randint(0, 29) == 0 

def obter_tempo_transacao():
    t = random.randint(0, 2)
    if t == 0: return 60      
    elif t == 1: return 90    
    else: 
         return 120          

def simular_atendimento():
    tempo_expediente = 14400 
    cronometro = 0
    fila_banco = Fila()
    guiches = [0, 0, 0]       
    total_clientes = 0
    tempo_total_espera = 0
    
    while cronometro < tempo_expediente or not fila_banco.vazia() or any(g > 0 for g in guiches):
        if cronometro < tempo_expediente and cliente_chegou():
            fila_banco.enfileirar(cronometro)
            total_clientes += 1
        for i in range(3):
            if guiches[i] == 0 and not fila_banco.vazia():
                chegada = fila_banco.desenfileirar()
                espera = cronometro - chegada
                tempo_total_espera += espera
                guiches[i] = obter_tempo_transacao()
        for i in range(3):
            if guiches[i] > 0:
                guiches[i] -= 1  
        cronometro += 1
        
    if total_clientes > 0:
            media_espera_minutos = (tempo_total_espera / total_clientes) / 60
    else:
            media_espera_minutos = 0 
    return total_clientes, media_espera_minutos