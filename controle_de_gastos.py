# PROGRAMA DE CONTROLE DE GASTOS
# O programa recebe 5 gastos digitados pelo usuário (descrição e valor)
# e mostra o total gasto, o maior gasto e quantos gastos passaram de R$ 50.


def solicitar_gastos():
    gastos = []
    for i in range(5):
        descricao = input('Descrição do gasto: ')
        valor = float(input('Valor do gasto: '))
        ficha = {'descricao': descricao, 'valor': valor}
        gastos.append(ficha)
    return gastos


def calcular_total(gastos):
    total = 0
    for gasto in gastos:
        total += gasto['valor']
    return total


def calcular_gastos_altos(gastos):
    cont = 0
    for gasto in gastos:
        if gasto['valor'] > 50:
            cont += 1
    return cont


def maior_gasto(gastos):
    maior = gastos[0]['valor']
    for gasto in gastos:
        if gasto['valor'] > maior:
            maior = gasto['valor']
    return maior


def main():
    gastos = solicitar_gastos()
    total = calcular_total(gastos)
    gastos_altos = calcular_gastos_altos(gastos)
    maior = maior_gasto(gastos)

    print(f'Seus gastos: {gastos}')
    print(f'Valor total: R${total:.2f}')
    print(f'Gastos acima de R$ 50: {gastos_altos}')
    print(f'Seu maior gasto: R${maior:.2f}')


main()