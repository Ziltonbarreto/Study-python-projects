import os

produtos = ['teclado', 'mouse', 'monitor', 'computador']
estoque = [2, 5, 9, 100]

def exibir_subtitulos(texto):
    os.system('cls')
    print(texto)
    print()

def menu():
    print("\n--- GERENCIADOR DE ESTOQUE ---\n")

    print("\n1. Adicionar Produto")
    print("2. Ver Estoque")
    print("3. Remover Produto")
    print("4. Sair")
        
def voltar_ao_menu():
    input('\nAperte ENTER para voltar ao menu principal!\n')
    main()

def escolher_opcao():

    opcao = int(input("Escolha uma opção: "))

    exibir_subtitulos('--- CADASTRAMENTO DE PRODUTOS ---')
    if opcao == 1:
        
        nome = input("Nome do produto: ")
        try:
            qtd = int(input("Quantidade: "))
            produtos.append(nome)
            estoque.append(qtd) # type: ignore
            print(f'Produto:{nome} | Quantidade:{qtd} (Adicionado com sucesso)')
            voltar_ao_menu()
        except ValueError:
            print("Erro: A quantidade deve ser um número inteiro!")
            voltar_ao_menu()

    elif opcao == 2:
        exibir_subtitulos('--- ESTOQUE ATUAL ---')
        for i, produto in enumerate(produtos):
            qnts = estoque[i]
            print(f'[{i+1}. {produto}: {qnts}]')
        voltar_ao_menu()

    elif opcao == 3:
        exibir_subtitulos('--- REMOVER PRODUTO ---')
        if not produtos:
            print('O estoque está vazio!')
        else:
            while True:
                for i, pdt in enumerate(produtos):
                    print(f'[{i+1} - {pdt}]')

                try:
                    indice = int(input('\n Digite o número do produto que deseja remover: '))
                    produto_removido = produtos.pop(indice)
                    estoque_removido = estoque.pop(indice)

                    print(f'Sucesso! O item {produto_removido} foi removido!')
                    voltar_ao_menu()
                
                except IndexError:
                    os.system('cls')
                    print('ERRO: Esse número digitado não existe na lista, Tente novamente!')
                    print('-' * 64)
                    
                except ValueError:
                    os.system('cls')
                    print('ERRO: Digite apenas números, Tente novamente!')
                    print('-' * 45)   
    elif opcao == 4:
        print('Como desejar, mas você irá está desligando o aplicativo\n')
        str(input('Deseja continuar digite OK!  '))   
        os.system('cls')     


def main():
    os.system('cls')
    menu()
    escolher_opcao()
    


if __name__ == '__main__':
    main()