from collections import deque

vetorExem = deque 
vetorExem = ["Computador", "Celular", "Carteira" "SmartWatch" ]

status = 0

while stat == 0:
    statpilha = input("1- Remover valor da pilha 2- Inseriar valor na pilha 3- Listar topo da pilha, Insira qualquer outro valor para sair do programa")   
    if statpilha == "1":
        vetorExem.pop()
        print(vetorExem)
    elif statpilha == "2":
        vetorExem.append(input("Digite o valor a ser inserido na pilha"))
        print(vetorExem)
    elif statpilha == "3":
        print(vetorExem [-1])
    else:
        stat = int(input("Digite 1 para sair do programa e 0 para continuar"))    
