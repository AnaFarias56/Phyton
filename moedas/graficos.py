import matplotlib.pyplot as plt
from index_grafico import get_cotacao

cotacoes = get_cotacao()

l_moedas = ['USD - Dólar', 'EUR - Euro', 'GBP - Libras']
l_valores = [1 / cotacoes ['USD'], 1 / cotacoes['EUR'], 1 / cotacoes['GBP']]

def grafico_barra(l_moedas, l_valores):

    plt.bar(l_moedas, l_valores)
    plt.title('Conversões para Real (BRL)')
    plt.xlabel('Moedas')
    plt.ylabel('BRL - R$')
    plt.show()

def grafico_pizza (l_moedas, l_valores):

    plt.pie(l_valores, labels=l_moedas)
    plt.title('Conversões para Real (BRL)')
    plt.show()



def grafico_dispersao(l_moedas, l_valores):

    plt.scatter(l_moedas, l_valores)
    plt.title('Conversões para Real (BRL)')
    plt.xlabel('Moedas')
    plt.ylabel('BRL - R$')
    plt.show()

