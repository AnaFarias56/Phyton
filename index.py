from classes.produto import Produto

def menu():
    print()
    print('1 - Listar produtos')
    print('2 - Inserir produto')
    print('3 - Alterar produto')
    print('4 - Excluir produtos')
    print('0 - Sair')

opcao = 1

while opcao != 0:

    menu()
    opcao = int(input('Escolha uma opção: '))

    match opcao:
        case 1:
            print('*************************************************************************************')
            Produto.listarTodos()
            print('*************************************************************************************')

    match opcao:
        case 2:
            codigo = input('Digite o código do produto: ')
            nome = input('Digite o nome do produto: ')
            quantidade = input('Digite o quantidade do produto: ')
            valor = input('Digite o valor do produto: ')

            produto = Produto(codigo, nome, quantidade, valor)
            produto.inserir()
           

    match opcao:
        case 3:
            Produto.listarTodos()

            selecionado = int(input('Qual item deseja alterar?'))

            item = Produto.consultar(selecionado)

            print(selecionado)
            print(item)

            quantidade = int(input('Qual a nova quantidade?'))
            valor = int(input('Qual o novo valor?'))

            produto = Produto(item["codigo"], item["nome"], quantidade, valor)
            produto.alterar(selecionado)

    match opcao:
        case 4:
            Produto.listarTodos()
            selecionado = int(input('Qual item deseja excluir? '))

            Produto.excluir(selecionado)
    

print()
print('Até a próxima!')