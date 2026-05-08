lista = []

while True:
    nome = input('Digite o nome vencedor: ').lower()

    if nome == 'fim':
        break

    lista.append(nome)

if len(lista) == 0:
    print('Nenhum nome foi digitado.')

else:

    maior = 0
    vencedores = []

    for nome in lista:

        total = lista.count(nome)

        # encontrou um novo maior
        if total > maior:
            maior = total
            vencedores = [nome]

        # empate
        elif total == maior:

            if nome not in vencedores:
                vencedores.append(nome)

    print(f'\nQuantidade de vitórias: {maior}')

    print('Vencedores:')

    for nome in vencedores:
        print(nome)