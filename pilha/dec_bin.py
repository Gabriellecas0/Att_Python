from pilha import Pilha  

def dec_para_bin(numero):
    if numero == 0:
        return "0"   
    pilha = Pilha()
    while numero > 0:
        resto = numero % 2
        pilha.empilhar(resto)
        numero = numero // 2  
    binario = ""
    while not pilha.vazia():
        binario += str(pilha.desempilhar()) 
    return binario
if __name__ == "__main__":
    num = 13
    resultado = dec_para_bin(num)
    print(f"O número {num} em binário é: {resultado}")
   