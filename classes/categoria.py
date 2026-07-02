from classes.abstrata import Abstrata

class Categoria(Abstrata):
    
    arquivo = 'db/categorias.json'

    def __init__(self, nome):
        self.nome = nome

    