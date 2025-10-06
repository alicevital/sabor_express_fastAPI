from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato

restaurante_praca = Restaurante('praça', 'gourmet')
bebida_refri = Bebida('Refrigerante Coca- Cola', 6.0, 'Lata')
bebida_refri.aplicar_desconto()
prato_frango_cubos = Prato('Frango cortado em cubos', 32.0, 'Pequeno')
prato_frango_cubos.aplicar_desconto()
restaurante_praca.adicionar_no_cardapio(bebida_refri)
restaurante_praca.adicionar_no_cardapio(prato_frango_cubos)

def main():
    restaurante_praca.exibir_cardapio

if __name__ == '__main__':
    main()