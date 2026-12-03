
# PROJETO CÓDIGO QUE RESOLVE
# Cotador de Planos de Saúde
# Autor: Felipe Pontes

# ========== DICIONÁRIO DE PREÇOS ==========

# Valores fictícios organizados pelas dez faixas etárias

planos = {
    'Plano A': {
        'Ambulatorial': {
            'Total': [90, 110, 130, 150, 170, 190, 220, 260, 310, 400],
            'Parcial': [120, 140, 160, 180, 210, 240, 280, 330, 390, 500]
        },
        'Enfermaria': {
            'Total': [150, 190, 230, 270, 310, 350, 400, 470, 550, 650],
            'Parcial': [180, 220, 270, 310, 360, 410, 470, 550, 650, 800]
        },
        'Apartamento': {
            'Total': [200, 240, 290, 340, 390, 450, 520, 610, 720, 900],
            'Parcial': [240, 290, 340, 400, 460, 530, 610, 720, 850, 1050]
        }
    },

    'Plano B': {
        'Enfermaria': {
            'Parcial': [170, 210, 250, 290, 340, 390, 450, 530, 630, 780]
        },
        'Apartamento': {
            'Parcial': [230, 280, 330, 380, 440, 510, 590, 690, 820, 1000]
        }
    },

    'Plano C': {
        'Enfermaria': {
            'Total': [140, 180, 220, 260, 300, 340, 390, 460, 540, 680],
            'Parcial': [180, 220, 260, 300, 350, 400, 460, 540, 640, 800],
            'Sem Coparticipação': [250, 300, 350, 410, 470, 540, 620, 730, 860, 1100]
        },
        'Apartamento': {
            'Total': [210, 250, 300, 350, 410, 470, 540, 630, 750, 950],
            'Parcial': [250, 300, 350, 400, 460, 530, 610, 700, 780, 850],
            'Sem Coparticipação': [320, 380, 440, 510, 590, 680, 780, 920, 1100, 1400]
        }
    }
}

faixas_etarias = [
    '0 a 18',
    '19 a 23',
    '24 a 28',
    '29 a 33',
    '34 a 38',
    '39 a 43',
    '44 a 48',
    '49 a 53',
    '54 a 58',
    '59 ou mais'
]

historico = []

# ========== MENU PRINCIPAL ==========

while True:

    print('=' * 50)
    print('          COTADOR DE PLANOS DE SAÚDE')
    print('=' * 50)
    print('[1] Realizar cotação')
    print('[2] Consultar tabelas de preços')
    print('[3] Consultar histórico de cotações')
    print('[0] Encerrar programa')
    print('=' * 50)

    opcao = input('Escolha uma opção: ').strip()

    while opcao not in ['0', '1', '2', '3']:
        print('Opção inválida!')
        opcao = input('Escolha uma opção: ').strip()

    # ========== FUNCIONALIDADE 1: REALIZAR COTAÇÃO ==========

    if opcao == '1':

        idades = []
        cotacoes = []

        # ENTRADA: quantidade de beneficiários

        quantidade = input('Quantidade de beneficiários: ').strip()

        while not quantidade.isdecimal() or int(quantidade) == 0:
            print('Informe um número inteiro maior que zero.')
            quantidade = input('Quantidade de beneficiários: ').strip()

        quantidade = int(quantidade)

        # ENTRADA: idade dos beneficiários

        for i in range(quantidade):

            idade = input(f'Idade do {i + 1}º beneficiário: ').strip()

            while not idade.isdecimal():
                print('Idade inválida!')
                idade = input(f'Idade do {i + 1}º beneficiário: ').strip()

            idades.append(int(idade))

        # Repetir enquanto houver novas consultas

        while True:

            # ENTRADA: seleção da operadora

            operadoras = list(planos.keys())

            print('\nOPERADORAS DISPONÍVEIS')

            for i in range(len(operadoras)):
                print(f'[{i + 1}] {operadoras[i]}')

            escolha = input('Escolha a operadora: ').strip()

            while not escolha.isdecimal() or not 1 <= int(escolha) <= len(operadoras):
                print('Operadora inválida!')
                escolha = input('Escolha a operadora: ').strip()

            operadora = operadoras[int(escolha) - 1]

            # ENTRADA: seleção da acomodação

            acomodacoes = list(planos[operadora].keys())

            print('\nACOMODAÇÕES DISPONÍVEIS')

            for i in range(len(acomodacoes)):
                print(f'[{i + 1}] {acomodacoes[i]}')

            escolha = input('Escolha a acomodação: ').strip()

            while not escolha.isdecimal() or not 1 <= int(escolha) <= len(acomodacoes):
                print('Acomodação inválida!')
                escolha = input('Escolha a acomodação: ').strip()

            acomodacao = acomodacoes[int(escolha) - 1]

            # ENTRADA: seleção da coparticipação

            tipos = list(planos[operadora][acomodacao].keys())

            print('\nTIPOS DE COPARTICIPAÇÃO')

            for i in range(len(tipos)):
                print(f'[{i + 1}] {tipos[i]}')

            escolha = input('Escolha a coparticipação: ').strip()

            while not escolha.isdecimal() or not 1 <= int(escolha) <= len(tipos):
                print('Opção inválida!')
                escolha = input('Escolha a coparticipação: ').strip()

            coparticipacao = tipos[int(escolha) - 1]

            # VARIÁVEIS AUXILIARES

            total = 0
            valores = []

            # PROCESSAMENTO: identificar a faixa etária

            for idade in idades:

                if idade <= 18:
                    faixa = 0
                elif idade <= 23:
                    faixa = 1
                elif idade <= 28:
                    faixa = 2
                elif idade <= 33:
                    faixa = 3
                elif idade <= 38:
                    faixa = 4
                elif idade <= 43:
                    faixa = 5
                elif idade <= 48:
                    faixa = 6
                elif idade <= 53:
                    faixa = 7
                elif idade <= 58:
                    faixa = 8
                else:
                    faixa = 9

                # Consultar e acumular os valores

                valor = planos[operadora][acomodacao][coparticipacao][faixa]

                valores.append(valor)
                total += valor

            # Armazenar o registro da cotação

            cotacao = {
                'operadora': operadora,
                'acomodacao': acomodacao,
                'coparticipacao': coparticipacao,
                'idades': idades.copy(),
                'valores': valores,
                'total': total
            }

            cotacoes.append(cotacao)
            historico.append(cotacao)

            # ENTRADA: continuidade da cotação

            resposta = input('\nDeseja consultar outro plano? [S/N]: ').strip().upper()

            while resposta not in ['S', 'N']:
                print('Resposta inválida!')
                resposta = input('Deseja consultar outro plano? [S/N]: ').strip().upper()

            if resposta == 'N':
                break

        # SAÍDA: resultados das cotações

        print('\n' + '=' * 50)
        print('             RESULTADOS DAS COTAÇÕES')
        print('=' * 50)

        print(f'Quantidade de beneficiários: {quantidade}')

        for i in range(len(cotacoes)):

            cotacao = cotacoes[i]

            print('\n' + '-' * 50)
            print(f'COTAÇÃO {i + 1} DE {len(cotacoes)}')
            print('-' * 50)

            print(f"Operadora: {cotacao['operadora']}")
            print(f"Acomodação: {cotacao['acomodacao']}")
            print(f"Coparticipação: {cotacao['coparticipacao']}")

            print('\nVALORES INDIVIDUAIS')

            for j in range(len(cotacao['idades'])):

                idade = cotacao['idades'][j]
                valor = cotacao['valores'][j]

                print(f'{idade} anos: R$ {valor:.2f}'.replace('.', ','))

            print('-' * 50)
            print(f"Total mensal: R$ {cotacao['total']:.2f}".replace('.', ','))
            print('-' * 50)

        input('\nPressione ENTER para voltar ao menu.')


    # ========== FUNCIONALIDADE 2: CONSULTAR TABELAS ==========

    elif opcao == '2':

        print('\n' + '=' * 50)
        print('              TABELA DE PREÇOS')
        print('=' * 50)

        # ENTRADA: seleção da operadora

        operadoras = list(planos.keys())

        for i in range(len(operadoras)):
            print(f'[{i + 1}] {operadoras[i]}')

        escolha = input('Escolha a operadora: ').strip()

        while not escolha.isdecimal() or not 1 <= int(escolha) <= len(operadoras):
            print('Operadora inválida!')
            escolha = input('Escolha a operadora: ').strip()

        operadora = operadoras[int(escolha) - 1]

        # ENTRADA: seleção da acomodação

        acomodacoes = list(planos[operadora].keys())

        print('\nACOMODAÇÕES DISPONÍVEIS')

        for i in range(len(acomodacoes)):
            print(f'[{i + 1}] {acomodacoes[i]}')

        escolha = input('Escolha a acomodação: ').strip()

        while not escolha.isdecimal() or not 1 <= int(escolha) <= len(acomodacoes):
            print('Acomodação inválida!')
            escolha = input('Escolha a acomodação: ').strip()

        acomodacao = acomodacoes[int(escolha) - 1]

        # ENTRADA: seleção da coparticipação

        tipos = list(planos[operadora][acomodacao].keys())

        print('\nTIPOS DE COPARTICIPAÇÃO')

        for i in range(len(tipos)):
            print(f'[{i + 1}] {tipos[i]}')

        escolha = input('Escolha a coparticipação: ').strip()

        while not escolha.isdecimal() or not 1 <= int(escolha) <= len(tipos):
            print('Opção inválida!')
            escolha = input('Escolha a coparticipação: ').strip()

        coparticipacao = tipos[int(escolha) - 1]

        # SAÍDA: exibição da tabela selecionada

        print('\n' + '-' * 50)
        print(f'Operadora: {operadora}')
        print(f'Acomodação: {acomodacao}')
        print(f'Coparticipação: {coparticipacao}')
        print('-' * 50)

        for i in range(len(faixas_etarias)):

            valor = planos[operadora][acomodacao][coparticipacao][i]

            print(f'{faixas_etarias[i]} anos: R$ {valor:.2f}'.replace('.', ','))

        print('-' * 50)

        input('\nPressione ENTER para voltar ao menu.')


    # ========== FUNCIONALIDADE 3: HISTÓRICO ==========

    elif opcao == '3':

        print('\n' + '=' * 50)
        print('            HISTÓRICO DE COTAÇÕES')
        print('=' * 50)

        if len(historico) == 0:
            print('Nenhuma cotação realizada.')

        else:

            print(f'Total de cotações realizadas: {len(historico)}')

            for i in range(len(historico)):

                cotacao = historico[i]

                print('\n' + '-' * 50)
                print(f'COTAÇÃO {i + 1}')
                print(f"Operadora: {cotacao['operadora']}")
                print(f"Acomodação: {cotacao['acomodacao']}")
                print(f"Coparticipação: {cotacao['coparticipacao']}")
                print(f"Beneficiários: {len(cotacao['idades'])}")

                for j in range(len(cotacao['idades'])):

                    idade = cotacao['idades'][j]
                    valor = cotacao['valores'][j]

                    print(f'{idade} anos: R$ {valor:.2f}'.replace('.', ','))

                print(f"Total mensal: R$ {cotacao['total']:.2f}".replace('.', ','))
                print('-' * 50)

        input('\nPressione ENTER para voltar ao menu.')

    # ========== ENCERRAMENTO ==========

    elif opcao == '0':

        print('\nObrigado por utilizar o Cotador de Planos de Saúde!')
        print('Programa encerrado.')
        break









