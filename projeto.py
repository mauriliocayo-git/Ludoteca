DADOS_jogo = dict()
from pathlib import Path
from rich import print

Path('auxiliar.txt').touch()
Path('DADOS_PESSOAS.txt').touch()

def add_lista_de_jogo():
    print('==' * 30)
    voltar = 0
    while True:
        try:
            voltar = int(input('Deseja adicionar um jogo ao catálogo?\n1 - Sim\n2 - Não\nEscolha uma das opções: '))
            if voltar == 1:
                print('==' * 30)
                DADOS_jogo['nome'] = input('Digite qual jogo deseja adicionar: ').lower().strip()
                with open('auxiliar.txt', 'r+', encoding='utf-8') as ledor:
                    linhas = ledor.read()
                    if DADOS_jogo['nome'] in linhas:
                        print(f"{DADOS_jogo['nome']} já está cadastrado.")
                        print('==' * 30)
                        break

                DADOS_jogo['Quantidade_player'] = int(input('Digite a quantidade em número de jogadores: '))
                DADOS_jogo['Quantidade_player'] = abs(DADOS_jogo['Quantidade_player'])
                DADOS_jogo['descrição'] = input('Digite a descrição do jogo: ').strip()

                with open('auxiliar.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write(
                        f"Jogo: {DADOS_jogo['nome']} | Jogadores: {DADOS_jogo['Quantidade_player']} | Descrição: {DADOS_jogo['descrição']}" + '\n')

                with open('emprestados.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write(
                        f"Jogo: {DADOS_jogo['nome']} | Jogadores: {DADOS_jogo['Quantidade_player']} | Descrição: {DADOS_jogo['descrição']}" + '\n')
                    print('==' * 30)
                    print(f"[green]Jogo adicionado à lista: {DADOS_jogo['nome'].title()}[/green]")
                    print('==' * 30)
                    break

            elif voltar == 2:
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
                break
            else:
                print('[red]Digite uma opção válida: 1 ou 2.[/red]')

        except ValueError:
            return '[red]Digite uma opção válida: 1 ou 2.[/red]'

def remover():
    confirmar = input(('==' * 30) + '\nDeseja remover um jogo?\n1 - Sim\n2 - Não\nEscolha: ')

    if confirmar == '1':
        indice_encontrado = None
        jogo = input('Digite qual jogo deseja remover: ').strip().lower()

        with open('auxiliar.txt', 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.read().splitlines()

        for i, linha in enumerate(linhas):
            if jogo in linha:
                indice_encontrado = i
                break

        if indice_encontrado is not None:
            print('==' * 30)
            print(f'[red]Jogo {jogo.capitalize()} removido com sucesso![/red]')
            print('==' * 30)
            linhas.pop(indice_encontrado)

            with open('auxiliar.txt', 'w', encoding='utf-8') as arquivo_retorno:
                resultado = [f'{item}\n' for item in linhas]
                arquivo_retorno.writelines(resultado)
        else:
            print(f'[red][ {jogo} não encontrado. ][/red]')
            print('==' * 30)

    elif confirmar == '2':
        print('-' * 30)
        print(f"[blue]{'Voltando ao menu.'.center(30)}[/blue]")
        print('-' * 30)
    else:
        print('[red][Opção inválida.][/red]')

def carregar_jogos():
    confirmar = input(('==' * 30) + '\nDeseja visualizar a lista de jogos?\n1 - Sim\n2 - Não\nEscolha: ')

    if confirmar == '1':
        resultado = ''
        print('==' * 30)

        with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
            print('Lista de jogo atual:')
            for item in arquivo:
                item = item.strip()
                resultado += item.replace(
                    'Jogo: ' + item.split('Jogo: ')[1].split(' |')[0],
                    'Jogo: ' + item.split('Jogo: ')[1].split(' |')[0].title()).replace(
                    'Descrição: ' + item.split('Descrição: ')[1],
                    'Descrição: ' + item.split('Descrição: ')[1].capitalize()) + '\n'

            if resultado != '':
                return f'{resultado.rstrip()}\n' + ('==' * 30)

            return '[green][Vázio. Adicione jogos com a opção "1" no menu.][/green]'

    elif confirmar == '2':
        print('-' * 30)
        print(f"[blue]{'Voltando ao menu.'.center(30)}[/blue]")
        print('-' * 30)
    else:
        print('[red][Opção inválida.][/red]')

def buscar_jogos():
    confirmar = input(('==' * 30) + '\nDeseja buscar um jogo?\n1 - Sim\n2 - Não\nEscolha: ')

    if confirmar == '1':
        resultado = ''

        with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
            for i in arquivo:
                resultado += i

        if resultado != '':
            print('==' * 30)
            print('Lista de jogos disponíveis:')

            for item in resultado.splitlines():
                nome = item.split('Jogo: ')[1].split(' |')[0]
                descricao = item.split('Descrição: ')[1]
                item = item.replace(
                    'Jogo: ' + nome,
                    'Jogo: ' + nome.title()
                ).replace(
                    'Descrição: ' + descricao,
                    'Descrição: ' + descricao.capitalize()
                )
                print(item)

            print('==' * 30)
            jogo = input('Digite qual o jogo que deseja buscar: ').lower().strip()

            with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
                for item in arquivo:
                    if jogo in item.lower():
                        print(f'[green]Jogo encontrado: {jogo.title()}[/green]\n' + ('==' * 30))
                        break
                else:
                    print(f'[red]| {jogo.title()} não encontrado na lista de jogos. |[/red]')
        else:
            print('[red][Lista vazia. Adicione jogos na opção "1" do menu.][/red]')

    elif confirmar == '2':
        print('-' * 30)
        print(f"[blue]{'Voltando ao menu.'.center(30)}[/blue]")
        print('-' * 30)
    else:
        print('[red][Opção inválida.][/red]')

def buscar_quantidade():
    confirmar = input(('==' * 30) + '\nDeseja buscar jogos por quantidade de jogadores?\n1 - Sim\n2 - Não\nEscolha: ')

    if confirmar == '1':
        print('==' * 30)
        resultado = []
        qntd = int(input('Digite a quantidade (em número) de jogadores máxima do jogo: '))
        qntd = abs(qntd)
        print('==' * 30)

        with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
            linhas = arquivo.read().splitlines()
            for linha in linhas:
                if f'Jogadores: {qntd} |' in linha:
                    nome = linha.split('Jogo: ')[1].split(' |')[0]
                    descricao = linha.split('Descrição: ')[1]

                    linha = linha.replace(
                        'Jogo: ' + nome,
                        'Jogo: ' + nome.title()
                    ).replace(
                        'Descrição: ' + descricao,
                        'Descrição: ' + descricao.capitalize()
                    )
                    resultado.append(linha)

        if resultado:
            resultado = '\n'.join(resultado)
            return f'[green]Jogos disponíveis com no máximo {qntd} jogadores[/green]:[blue]\n{resultado}\n[/blue]' + ('==' * 30)

        return '[red][Nenhum jogo disponível com essa quantidade máxima de jogadores.][/red]'

    elif confirmar == '2':
        print('-' * 30)
        print(f"[blue]{'Voltando ao menu.'.center(30)}[/blue]")
        print('-' * 30)
    else:
        print('[red][Opção inválida.][/red]')

def emprestimo():
    import re
    from datetime import datetime, timedelta

    format_numero = r"(\(\d{2}\)|\d{2})\s?9\d{4}-?\d{4}"
    format_cep = r'\d{5}.?\d{3}'

    print('==' * 30)
    dados = dict()

    while True:
        try:
            emprestar = int(input('Deseja pegar um jogo emprestado?\n'
                                  '1 - Sim\n'
                                  '2 - Não\n'
                                  'Digite uma opção: '))
            print('==' * 30)

            if emprestar == 1:
                dados['nome'] = input('Digite seu nome: ').capitalize()

                while True:
                    numero = input('Digite seu telefone: ')
                    if re.fullmatch(format_numero, numero):
                        dados['numero'] = numero
                        break
                    else:
                        print('[red]Digite o numero no formato correto(ex.: (99) 99999-9999): [/red]')

                while True:
                    cep = input('Digite seu cep: ')
                    if re.fullmatch(format_cep, cep):
                        dados['cep'] = cep
                        break
                    else:
                        print(f'[red]Formato correto do cep *****.***[/red]')

                while True:
                    jogo_empres = input("Qual jogo você quer pegar emprestado? ").strip()

                    with open("auxiliar.txt", "r", encoding="utf-8") as arquivo:
                        for jogo in arquivo:
                            if jogo_empres.lower() in jogo.strip().lower():
                                dados["jogo_emprestado"] = jogo.strip()
                                break
                        else:
                            print("[red]Não encontrado.[/red]")
                            print("[yellow]Digite um jogo que está na lista de jogos.[/yellow]")
                            continue

                    indice_encontrado = None

                    with open('auxiliar.txt', 'r', encoding='utf-8') as arquivo:
                        linhas = arquivo.read().splitlines()

                    for i, linha in enumerate(linhas):
                        if jogo_empres in linha:
                            indice_encontrado = i
                            break

                    if indice_encontrado is not None:
                        linhas.pop(indice_encontrado)
                        with open('auxiliar.txt', 'w', encoding='utf-8') as arquivo_retorno:
                            resultado = [f'{item}\n' for item in linhas]
                            arquivo_retorno.writelines(resultado)
                    break

                hoje = datetime.now()
                devolucao = hoje + timedelta(days=15)

                dados['DATA-EMPRESTIMO'] = hoje.strftime('%d/%m/%Y')
                dados['DATA-DEVOLUCAO'] = devolucao.strftime('%d/%m/%Y')

                print('==' * 30)
                print(f"[green]{dados['nome']} realizou o empréstimo com sucesso![/green]")
                print('==' * 30)

                with open('DADOS_PESSOAS.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write(
                        'Nome: ' + dados['nome'] + ' | ' + 'Telefone: ' + dados['numero'] + ' | ' + 'CEP: ' + dados[
                            'cep'] + ' | ' + 'Detalhes do empréstimo: ' + dados[
                            'jogo_emprestado'] + ' | ' + 'Data do empréstimo/devolução: ' + dados[
                            'DATA-EMPRESTIMO'] + ' - ' + dados['DATA-DEVOLUCAO'] + '\n')

                print('-' * 30)
                print('Volte sempre!!!'.center(30))
                print('-' * 30)
                break

            elif emprestar == 2:
                print('==' * 30)
                print('Volte sempre!!!'.center(30))
                print('==' * 30)
                break

            elif emprestar < 1 or emprestar > 2:
                print('[red]Digite uma opção valida![/red]')

        except ValueError:
            raise 'Digite um valor valido!'

def devolucao():
    import re

    format_numero = r"(\(\d{2}\)|\d{2})\s?9\d{4}-?\d{4}"

    print('==' * 30)
    dados = dict()

    while True:
        try:
            devolver = int(input('Deseja devolver algum jogo?\n'
                                 '1 - Sim\n'
                                 '2 - Não\n'
                                 'Digite uma opção: '))
            print('==' * 30)

            if devolver == 1:
                dados['nome'] = input('Digite seu nome: ').strip().capitalize()

                while True:
                    numero = input('Digite seu numero: ').strip()
                    if re.fullmatch(format_numero, numero):
                        dados['numero'] = numero
                        break
                    else:
                        print('[red]Digite o numero no formato correto(ex.: (99) 99999-9999): [/red]')

                dados['Jogo'] = input('Digite o nome do jogo: ').strip().lower()

                if not dados['nome'] or not dados['Jogo']:
                    print('[red]Nome e jogo não podem ficar vazios![/red]')
                    continue

                pessoa_dados = None

                with open('DADOS_PESSOAS.txt', 'r', encoding='utf-8') as arquivo:
                    linhas = arquivo.read().splitlines()

                for i, linha in enumerate(linhas):
                    if dados['nome'].lower() in linha.lower() and dados['numero'] in linha and dados['Jogo'] in linha.lower():
                        pessoa_dados = i
                        resultado_nome_jogo = ''

                        with open('emprestados.txt', 'r', encoding='utf-8') as arquivo_emprestimo:
                            resultado_emprestimo = arquivo_emprestimo.readlines()

                            for j, item in enumerate(resultado_emprestimo):
                                if dados['Jogo'] in item.lower():
                                    resultado_nome_jogo += resultado_emprestimo[j]
                                    break

                        with open('auxiliar.txt', 'a', encoding='utf-8') as arquivo_auxiliar:
                            arquivo_auxiliar.writelines(resultado_nome_jogo)
                        break

                if pessoa_dados is not None:
                    print('==' * 30)
                    print(f"[green]Jogo {dados['Jogo'].title()} devolvido com sucesso![/green]")
                    print('==' * 30)

                    linhas.pop(pessoa_dados)

                    with open('DADOS_PESSOAS.txt', 'w', encoding='utf-8') as arquivo_retorno:
                        resultado = [f'{item}\n' for item in linhas]
                        arquivo_retorno.writelines(resultado)

                    print('-' * 30)
                    print('Volte sempre!!!'.center(30))
                    print('-' * 30)
                    break

                else:
                    print(f'[red][Pessoa não encontrada.][/red]')
                    continue

            elif devolver == 2:
                print('==' * 30)
                print('Volte sempre!!!'.center(30))
                print('==' * 30)
                break

            elif devolver < 1 or devolver > 2:
                print('[red]Digite uma opção valida![/red]')

        except ValueError:
            raise '[red]Digite apenas as opções validas![/red]'

def lista_de_emprestimo():
    confirmar = input(('==' * 30) + '\nDeseja visualizar a lista de emprestados?\n1 - Sim\n2 - Não\nEscolha: ')

    if confirmar == '1':
        resultado = ''
        print('==' * 30)

        with open('DADOS_PESSOAS.txt', 'r', encoding="utf-8") as arquivo:
            print('Lista de emprestantes:')

            for item in arquivo:
                item = item.strip()

                if 'Jogo: ' in item:
                    nome = item.split('Jogo: ')[1].split(' |')[0] if 'Detalhes do empréstimo: ' in item else ''
                    if nome:
                        item = item.replace('Jogo: ' + nome, 'Jogo: ' + nome.title())
                        descricao = item.split('Descrição: ')[1]
                        item = item.replace('Descrição: ' + descricao, 'Descrição: ' + descricao.capitalize())

                resultado += item + '\n'

            if resultado != '':
                print(resultado.strip())
                print('==' * 30)
            else:
                print('[yellow][Vázio, nenhum emprestimo realizado.][/yellow]')
                print('==' * 30)

    elif confirmar == '2':
        print('-' * 30)
        print(f"[blue]{'Voltando ao menu.'.center(30)}[/blue]")
        print('-' * 30)
    else:
        print('[red][Opção inválida.][/red]')

n = 0
mostrar_menu = True

while n != 9:
    if mostrar_menu:
        print('MENU:', '1 - Adicionar jogo', '2 - Remover jogo', '3 - Lista de jogos','4 - Buscar jogos',
              '5 - Buscar jogo por número de jogadores', '6 - Fazer empréstimo', '7 - Devolver',
              '8 - Lista de emprestados', '9 - Fechar menu', sep='\n')

    try:
        n = int(input('Escolha uma das opções do menu: '))
        mostrar_menu = True

        if n < 1 or n > 9:
            print('[red][Opção inválida.][/red]')

        elif n == 1:
            add_lista_de_jogo()

        elif n == 2:
            remover()

        elif n == 3:
            print(carregar_jogos())

        elif n == 4:
            buscar_jogos()

        elif n == 5:
            print(buscar_quantidade())

        elif n == 6:
            emprestimo()

        elif n == 7:
            devolucao()

        elif n == 8:
            lista_de_emprestimo()

        elif n == 9:
            print('==' * 30)
            print(f"[green]{'Obrigado por utilizar nosso catálogo de jogos!'.center(60)}[/green]")
            print('Volte sempre!!!'.center(60))
            print('==' * 30)

    except ValueError:
        print('[red]Valor inválido! Digite uma das opções apresentadas no menu acima, por exemplo: 1[/red].')
        continue
