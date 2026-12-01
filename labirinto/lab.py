import random
from pilha import Pilha

def criar_labirinto(n=15):
    lab = [['livre' for _ in range(n)] for _ in range(n)]
    
    for i in range(n):
        lab[0][i] = 'parede'
        lab[n-1][i] = 'parede'
        lab[i][0] = 'parede'
        lab[i][n-1] = 'parede'  
    for i in range(1, n-1):
        for j in range(1, n-1):
            if random.randint(0, 2) == 0:
                lab[i][j] = 'parede'
    lab[1][1] = 'livre'
    lab[n-2][n-1] = 'livre'
    return lab

def resolver_labirinto(lab):
    n = len(lab)
    i, j = 1, 1                 
    saida_i, saida_j = n-2, n-1  
    pilha = Pilha()
    pilha.empilhar(i * 100 + j) 
    lab[i][j] = 'visitada'       
    
    while not pilha.vazia():
        if i == saida_i and j == saida_j:
            return True          
        movimento_feito = False
        
        for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < n and lab[ni][nj] == 'livre':
                pilha.empilhar(ni * 100 + nj) 
                i, j = ni, nj                 
                lab[i][j] = 'visitada'        
                movimento_feito = True
                break                         
        if not movimento_feito: 
            lab[i][j] = 'beco'        
            pilha.desempilhar()      
            if not pilha.vazia():      
                anterior = pilha.topo()
                i = anterior // 100   
                j = anterior % 100     
            else:
                break                 
    return False