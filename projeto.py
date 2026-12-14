DADOS_jogo = dict()
from pathlib import Path
Path('auxiliar.txt').touch()
Path('DADOS_PESSOAS.txt').touch()

def lista_de_jogos():
    print('==' * 30)
    voltar= 0
    while True:
        try:
            voltar = int(input('Deseja adicionar um jogo ao catálogo?\n1 - Sim\n2 - Não\nEscolha uma das opções: '))
            if voltar == 1:
                print('==' * 30)
                DADOS_jogo['nome'] = input('Digite qual jogo deseja adicionar: ').lower().strip()
                with open('auxiliar.txt', 'r+', encoding='utf-8') as ledor:
                    linhas = ledor.read()
                    if DADOS_jogo['nome'] in linhas:
                        print(f'{DADOS_jogo['nome']} já está cadastrado.')
                        print('==' * 30)
                        break
                DADOS_jogo['Quantidade_player'] = int(input('Digite a quantidade em número de jogadores: '))
                DADOS_jogo['Quantidade_player']=abs(DADOS_jogo['Quantidade_player'])
                DADOS_jogo['descrição'] = input('Digite a descrição do jogo: ').strip()

                with open('auxiliar.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write(f'Jogo: {DADOS_jogo['nome']} | Jogadores: {DADOS_jogo['Quantidade_player']} | Descrição: {DADOS_jogo['descrição']}'+'\n')
                with open('emprestados.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write(f'Jogo: {DADOS_jogo['nome']} | Jogadores: {DADOS_jogo['Quantidade_player']} | Descrição: {DADOS_jogo['descrição']}'+'\n')
                    print('==' * 30)
                    print(f"Jogo adicionado à lista: {DADOS_jogo['nome'].capitalize()}")
                    print('==' * 30)
                    break
            elif voltar == 2:
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
                break
            else:
                print('Digite uma opção válida: 1 ou 2.')

        except ValueError:
            return 'Digite uma opção válida: 1 ou 2.'
        

def remover():
    indice_encontrado = None
    jogo = input('Digite qual jogo deseja remover: ').strip().lower()
    with open('auxiliar.txt', 'r', encoding='utf-8') as arquivo:
        linhas = arquivo.read()
        linhas = linhas.splitlines()
    for i, linha in enumerate(linhas):
        if jogo in linha:
            indice_encontrado = i
            break
    if indice_encontrado is not None:
        print('==' * 30)
        print(f'Jogo {jogo.capitalize()} removido com sucesso!')
        print('==' * 30)
        linhas.pop(indice_encontrado)
        with open('auxiliar.txt', 'w', encoding='utf-8') as arquivo_retorno:
            resultado = [f'{item}\n' for item in linhas]
            arquivo_retorno.writelines(resultado)
    else:
        print(f'[ {jogo} não encontrado. ]')
        print('==' * 30)

def carregar_jogos():
    resultado = ''
    print('==' * 30)
    with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
        print('Lista de jogo atual:')
        for item in arquivo:
            item = item.strip()
            resultado += item.replace(
    'Jogo: ' + item.split('Jogo: ')[1].split(' |')[0],
    'Jogo: ' + item.split('Jogo: ')[1].split(' |')[0].capitalize()).replace(
    'Descrição: ' + item.split('Descrição: ')[1],
    'Descrição: ' + item.split('Descrição: ')[1].capitalize()) + '\n'
        if resultado != '':
            return f'{resultado.rstrip()}\n' + ('==' * 30)
        
        return '[Vázio. Adicione jogos com a opção "1" no menu.]'


def buscar_jogos():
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
                'Jogo: ' + nome.capitalize()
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
                    return f'Jogo encontrado: {jogo.capitalize()}\n' + ('==' * 30)
        return f'| {jogo.capitalize()} não encontrado na lista de jogos. |'
    else:
        print('[Lista vazia. Adicione jogos na opção "1" do menu.]')

def buscar_quantidade():
    print('==' * 30)
    resultado = []
    qntd = int(input('Digite a quantidade (em número) de jogadores máxima do jogo: '))
    qntd=abs(qntd)
    print('==' * 30)
    with open('auxiliar.txt', 'r', encoding="utf-8") as arquivo:
        linhas = arquivo.read().splitlines()

        for linha in linhas:
            if f'Jogadores: {qntd} |' in linha:
                nome = linha.split('Jogo: ')[1].split(' |')[0]
                descricao = linha.split('Descrição: ')[1]

                linha = linha.replace(
                    'Jogo: ' + nome,
                    'Jogo: ' + nome.capitalize()
                ).replace(
                    'Descrição: ' + descricao,
                    'Descrição: ' + descricao.capitalize()
                )

                resultado.append(linha)

    if resultado:
        resultado = '\n'.join(resultado)
        return f'Jogos disponíveis com no máximo {qntd} jogadores:\n{resultado}\n' + ('==' * 30)

    return '[Nenhum jogo disponível com essa quantidade máxima de jogadores.]'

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
                    try:
                        numero = input('Digite seu telefone: ')
                        if re.fullmatch(format_numero, numero):
                            dados['numero'] = numero
                            break
                        else:
                            print('Digite o numero no formato correto(ex.: (99) 99999-9999): ')
                    except:
                        raise 'Digite o formato valido para numero exemplo: (83) 99123-4567'
                while True:
                    try:
                        cep = input('Digite seu cep: ')
                        if re.fullmatch(format_cep, cep):
                            dados['cep'] = cep
                            break
                        else:
                            print(f'Formato correto do cep *****.***')
                    except:
                        raise 'Digite o formato valido para cep exemplo: 58135-000'

                while True:
                    jogo_empres = input("Qual jogo você quer pegar emprestado?: ").strip()

                    with open("auxiliar.txt", "r", encoding="utf-8") as arquivo:
                        for jogo in arquivo:
                            if jogo_empres.lower() in jogo.strip().lower():
                                dados["jogo_emprestado"] = jogo.strip()
                                break
                            else:
                                print("Não encontrado.")
                                print("Digite um jogo que está na lista de jogos.")
                                continue
                    indice_encontrado=None
                    with open('auxiliar.txt', 'r', encoding='utf-8') as arquivo:
                        linhas = arquivo.read()
                        linhas = linhas.splitlines()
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
                print(f"{dados['nome']} realizou o empréstimo com sucesso!")
                print('==' * 30)
                with open('DADOS_PESSOAS.txt', 'a', encoding='utf-8') as arquivo:
                    arquivo.write('Nome: ' + dados['nome'] + ' | ' + 'Telefone: ' + dados['numero'] + ' | ' + 'CEP: ' + dados[
                            'cep'] + ' | ' + 'Detalhes do empréstimo: ' + dados[
                            'jogo_emprestado'] + ' | ' + 'Data do empréstimo/devolução: ' + dados[
                            'DATA-EMPRESTIMO'] + ' - ' + dados['DATA-DEVOLUCAO']+'\n')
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
                print('Digite uma opção valida!')
        except:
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
                dados['nome'] = input('Digite seu nome: ').capitalize()
                while True:
                    try:
                        numero = input('Digite seu numero: ')
                        if re.fullmatch(format_numero, numero):
                            dados['numero'] = numero
                            break
                        else:
                            print('Digite o numero no formato correto(ex.: (99) 99999-9999): ')
                    except:
                        raise 'Digite o formato valido para numero exemplo: (83) 99123-4567'
                dados['Jogo']=input('Digite o nome do jogo: ').lower()
                pessoa_dados = None
                with open('DADOS_PESSOAS.txt', 'r', encoding='utf-8') as arquivo:
                    linhas = arquivo.read()
                    linhas = linhas.splitlines()
                for i, linha in enumerate(linhas):
                    if dados['nome'] in linha and dados['numero'] in linha and dados['Jogo'] in linha:
                        pessoa_dados = i
                        resultado_nome_jogo = ''
                        with open('emprestados.txt', 'r', encoding='utf-8') as arquivo_emprestimo:
                            resultado_emprestimo = arquivo_emprestimo.readlines()
                            for j, item in enumerate(resultado_emprestimo):
                                if dados['Jogo'] in item:
                                    resultado_nome_jogo += resultado_emprestimo[j]
                                    break
                        with open('auxiliar.txt', 'a', encoding='utf-8') as arquivo_auxiliar:
                            arquivo_auxiliar.writelines(resultado_nome_jogo)

                if pessoa_dados is not None:
                    print('==' * 30)
                    print(f"Jogo {dados['Jogo'].capitalize()} devolvido com sucesso!")
                    print('==' * 30)
                    linhas.pop(pessoa_dados)
                    with open('DADOS_PESSOAS.txt', 'w', encoding='utf-8') as arquivo_retorno:
                        resultado = [f'{item}\n' for item in linhas]
                        arquivo_retorno.writelines(resultado)
                    break
                else:
                    return f'[Pessoa não encontrada.]'
#linhas abaixo são apenas para apresentar a informação de encerramento do processo
            if devolver==1:
                print('==' * 30)
                print('Volte sempre!!!'.center(30))
                print('==' * 30)
                break
            elif devolver==2:
                print('==' * 30)
                print('Volte sempre!!!'.center(30))
                print('==' * 30)
                break
            elif devolver < 1 or devolver > 2:#caso o um usuário digite uma opção inválida
                print('Digite uma opção valida!')
        except:
            raise'Digite apenas as opções validas'
def lista_de_emprestimo():
    resultado = ''#cria uma string vazia para receber o valor final 
    print('==' * 30)
    with open('DADOS_PESSOAS.txt', 'r', encoding="utf-8") as arquivo:
        print('Lista de emprestantes:')
        for item in arquivo:
            item = item.strip()#separa os itens do arquivo na formatação correta
            resultado += item + '\n'#adiciona o testo na string vazia

        if resultado != '':
            print(resultado.strip())#apresenta o resultado cortando caracteres indesejados do início e do final
            print('==' * 30)
        else:
            print('[Vázio, nenhum emprestimo realizado.]')#caso não haja itens na lista de emprestantes
            print('==' * 30)

n = 0
mostrar_menu = True

while n != 9:
    if mostrar_menu:#menu a ser apresentado para escolha do usuário
        print('MENU:\n1 - Adicionar jogo\n2 - Remover jogo\n3 - Lista de '
            'jogos\n4 - Buscar jogos\n5 - Buscar jogo por número de jogadores\n6 - Fazer '
            'empréstimo\n7 - Devolver\n8 - Lista de emprestados\n9 - Fechar menu')

    try:
        n = int(input('Escolha uma das opções do menu: '))
        mostrar_menu = True

        if n < 1 or n > 9:#caso digite uma opção inexistente no menu
            print('[Opção inválida.]')

        elif n == 1:#abre a opção de adicionar jogo
            lista_de_jogos()

        elif n == 2:#abre a opção de remover jogo
            confirmar = input(('==' * 30) + '\nDeseja remover um jogo?\n1 - Sim\n2 - Não\nEscolha: ')#confirmação
            if confirmar == '1':
                remover()
            elif confirmar == '2':
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
            else:
                print('[Opção inválida.]')

        elif n == 3:#abre a opção de visualizar lista de jogos
            confirmar = input(('==' * 30) + '\nDeseja visualizar a lista de jogos?\n1 - Sim\n2 - Não\nEscolha: ')#confirmação
            if confirmar == '1':
                print(carregar_jogos())
            elif confirmar == '2':
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
            else:
                print('[Opção inválida.]')

        elif n == 4:#abre a opção de buscar jogo na lista
            confirmar = input(('==' * 30) + '\nDeseja buscar um jogo?\n1 - Sim\n2 - Não\nEscolha: ')#confirmação
            if confirmar == '1':
                print(buscar_jogos())
            elif confirmar == '2':
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
            else:
                print('[Opção inválida.]')

        elif n == 5:#abre a opção de buscar jogo por número de jogadores
            confirmar = input(('==' * 30) + '\nDeseja buscar jogos por quantidade de jogadores?\n1 - Sim\n2 - Não\nEscolha: ')#confirmação
            if confirmar == '1':
                print(buscar_quantidade())
            elif confirmar == '2':
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
            else:
                print('[Opção inválida.]')

        elif n == 6:#abre a opção de realizar empréstimo
            emprestimo()

        elif n == 7:#abre a opção de devolver jogo
            devolucao()

        elif n == 8:#abre a opção de visualizar emprestantes
            confirmar = input(('==' * 30) + 'Deseja visualizar a lista de emprestados?\n1 - Sim\n2 - Não\nEscolha: ')#confirmação
            if confirmar == '1':
                lista_de_emprestimo()
            elif confirmar == '2':
                print('-' * 30)
                print('Voltando ao menu.'.center(30))
                print('-' * 30)
            else:
                print('[Opção inválida.]')

        elif n == 9:#encerra o menu/while
            print('==' * 30)
            print('Obrigado por utilizar nosso catálogo de jogos!'.center(60))
            print('Volte sempre!!!'.center(60))
            print('==' * 30)

    except ValueError:#caso o usuário não digite uma opção válida, o processo não será encerrado
        print('Valor inválido! Digite uma das opções apresentadas no menu acima, por exemplo: 1.')
        continue