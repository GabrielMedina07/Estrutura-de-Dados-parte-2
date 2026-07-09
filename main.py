from Lista import Lista

lista = Lista()
opcao = -1

while opcao != 0:
    print("\n1) Adicionar | 2) Remover | 3) Imprimir | 4) Imprimir Reverso | 0) Sair")
    opcao = int(input("Escolha: "))
    
    if opcao == 1:
        end = input("Endereço a visitar: ")
        lista.add(end)
    elif opcao == 2:
        end = input("Endereço a remover: ")
        lista.remover(end)
    elif opcao == 3:
        lista.imprimir()
    elif opcao == 4:
        lista.imprimirReverso()