# PROGRAMA COMPLETO PARA CALCULAR NOTAS
# O programa recebe 5 notas digitadas pelo usuário e mostra a média, a maior nota e quantas notas são maiores ou iguais a 6.


def solicitar_notas():
    notas = []
    for i in range(5): 
        solicitar = float(input('Digite sua nota: '))
        notas.append(solicitar)
    return notas


def calcular_media(notas):
    return sum(notas) / len(notas)


def maior_nota(notas):
    return max(notas)


def contar_aprovados(notas):
    cont = 0
    for i in notas:
        if i >= 6:
            cont += 1
    return cont


# PARTE PRINCIPAL --> CHAMADA()
def main():  
    notas = solicitar_notas() 
    media = calcular_media(notas)
    maior = maior_nota(notas)
    aprovados = contar_aprovados(notas)

    print(f'Suas notas: {notas}')
    print(f'A média das notas: {media}')
    print(f'A maior nota: {maior}')
    print(f'Notas maiores ou iguais a 6: {aprovados}')


# CHAMADA (liga o programa)
main()