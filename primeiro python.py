# Exercício 4.1.1
print('Escolha o que deseja comprar:')
print('1 - Maçã')
print('2 - Laranja')
print('3 - Banana')
print('0 - para encerrar')
produto = 4
prodfinal = 0
totalfinal = 0
pagar = 0
produto = int(input('Qual sua escolha?'))

while (produto != 0):
    
    if (produto == 1):
        print(f'Valor da maçã: R$2,30 cada.')
        qtd = int(input('Quantas unidades?'))
        pagar = qtd * 2.3
        print(f'Valor da compra de maçã: R$ {pagar:.2f}')
    else:
        if (produto == 2):
            print(f'Valor da laranja: R$3,60 cada.')
            qtd = int(input('Quantas unidades?'))
            pagar = qtd * 3.6
            print(f'Valor da compra de laranja: R$ {pagar:.2f}')
        else:
            if (produto == 3):
                print(f'Valor da banana: R$1,85 cada.')
                qtd = int(input('Quantas unidades?'))
                pagar = qtd * 1.85
                print(f'Valor da compra de banana: R$ {pagar:.2f}')
            else:
                print('Produto inexistente!')

    prodfinal = prodfinal + qtd;
    totalfinal = totalfinal + pagar;
    print ("deseja comprar mais alguma coisa?")
    opcao = input("Digite 's' para sim ou 'n' para não: ")
    if (opcao == 'n'):
        produto = 0
    else:
        produto = int(input('Qual sua escolha?'))
        qtd = int(input('Quantas unidades?'))


print(f'Total de produtos comprados: {prodfinal}')
print(f'Total a pagar: R$ {totalfinal:.2f}')