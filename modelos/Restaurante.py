from modelos.Avaliacao import Avaliacao


class Restaurante:
    """
    Inicializa uma instância de Restaurante.

    Parâmetros:
    - nome (str): O nome do restaurante.
    - categoria (str): A categoria do restaurante.
    """
    
    restaurantes = []
    def __init__(self, nome, categoria):
        self._nome       = nome.title()  #transforma a primeira letra das palavras como Maiúscula. .upper deixa todas as letras MAIÚSCULAS
        self._categoria  = categoria
        self._ativo      = False        #ao colocar o _, indica que o atributo é privado e que não se espera que seja modificado de modo externo
        self._avaliacao  = []
        Restaurante.restaurantes.append(self)
    
    def __str__(self):
        """Retorna uma representação em string do restaurante."""
        return f' {self._nome} | {self._categoria}'
    
    @classmethod
    def listar_restaurantes(cls):
        """Exibe uma lista formatada de todos os restaurantes."""
        print(f'{"Nome do restaurante:".ljust(20)} | {"Categoria:".ljust(20)} | {"Avaliacao:".ljust(20) } | {"Status:"}')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(20)} | {restaurante._categoria.ljust(20)} | {str(restaurante.media_avaliacoes).ljust(20)} | {restaurante.ativo}')
    
    def alterar_estado(self):
        """Alterna o estado de atividade do restaurante."""
        self._ativo = not self._ativo
    
    def receber_avaliacao(self, cliente, nota):
        """
        Registra uma avaliação para o restaurante.

        Parâmetros:
        - cliente (str): O nome do cliente que fez a avaliação.
        - nota (float): A nota atribuída ao restaurante (entre 0 e 10).    
        """
        if 0 <= nota <= 10:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)    
    
    @property 
    def ativo(self):
        """Retorna um símbolo indicando o estado de atividade do restaurante."""
        return "✅" if self._ativo else "🚫"
    
    @property    
    def media_avaliacoes(self):
        """Calcula e retorna a média das avaliações do restaurante."""
        soma_notas = 0
        
        if not self._avaliacao:
            return "Sem avaliações"
        else:
            soma_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
            quantidade_notas = len(self._avaliacao)
            return round((soma_notas / quantidade_notas)/2, 1)  #retorna a média com 1 digito decimal
        




#restaurantes_lista = [vars(restaurante_dons), vars(restaurante_arabica)]

