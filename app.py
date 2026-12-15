from modelos.Restaurante import Restaurante

restaurante_dons    = Restaurante("Dons", "Italiano")
restaurante_dons.alterar_estado()
restaurante_dons.receber_avaliacao("Antor", 8)
restaurante_dons.receber_avaliacao("Giulie", 10)
restaurante_dons.receber_avaliacao("Valen", 9)

restaurante_arabica = Restaurante("Arabica", "Árabe")

restaurante_alfredi = Restaurante("Alfredi", "Francesa")


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()