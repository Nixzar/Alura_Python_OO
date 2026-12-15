class Avaliacao:
    """
    Inicializa uma instãncia de Avaliação
    
    Parâmetros:
    - cliente (str): Nome de quem avaliou
    - nota (float): Nota dada ao restaurante
    """
    
    def __init__ (self, cliente, nota):
        self._cliente = cliente
        self._nota = nota