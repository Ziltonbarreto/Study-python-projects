import os

restaurantes = [{'nome':'Comida Caseira da Vovó','categoria':'Comida caseira','ativo':True},
                {'nome':'Pizzaria da Nana','categoria':'Pizza','ativo':False},
                {'nome':'Lanche do Igão','categoria':'Hambúrguer','ativo':True}]

def exibir_nome_programa():
    print('𝓢𝓪𝓫𝓸𝓻 𝓮𝔁𝓹𝓻𝓮𝓼𝓼\n')

def exibir_opcoes():   
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():

    exibir_subtitulos('Finalizando app!')

def voltar_ao_menu_principal():
    input('\nAperte ENTER para voltar ao menu principal! ')
    main()

def exibir_subtitulos(texto):
    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def opcao_invalida():
    exibir_subtitulos('Opção invalida!')
    voltar_ao_menu_principal()

def cadastro_novo_restaurantes():
    exibir_subtitulos('Cadastre seu restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante para cadastro:\n')
    categoria = input(f'Digite qual a categoria do restaurante {nome_do_restaurante}:\n')
    dados_do_restaurante = {'nome':nome_do_restaurante,
                            'categoria':categoria, 'ativo':False}
    restaurantes.append(dados_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
    voltar_ao_menu_principal()

def listar_restaurantes():
    exibir_subtitulos('Listando restaurantes')

    print(f'{'Nome do restaurante'.ljust(24)} | {'Categoria'.ljust(20)} | Status')
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome']
        categoria = restaurante['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(22)} | {categoria.ljust(20)} | {ativo}')
    
    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    exibir_subtitulos('Alternar o estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado:\n ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'\nO restaurante {nome_restaurante} foi atividado com sucesso!' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso!'
            print(mensagem)

    if not restaurante_encontrado:
        print('Restaurante não encontrado!')       
       
    voltar_ao_menu_principal()

def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastro_novo_restaurantes()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()        

def main():
    os.system('cls')
    exibir_nome_programa()
    exibir_opcoes()
    escolher_opcao()


if __name__ == '__main__':
    main()