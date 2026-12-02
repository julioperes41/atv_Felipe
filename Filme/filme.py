

class Filme:
    def __init__(self, titulo, genero, duracao, ano, classificacao): 
        self._nome = self._validar_string(titulo,"titulo")
        self._cantor = self._validar_string(genero,"genero")
        self._genero = self._validar_string(duracao,"duracao")
        self._duracao = self._validar_int(ano,"ano")
        self._ano = self._validar_int(classificacao,"classificacao")



        @staticmethod
    def _validar_classificacao(valor):
        opcoes = ("L", "10", "12", "14", "16", "18")

        # Deve ser string E estar exatamente entre as opções permitidas
        if not isinstance(valor, str) or valor not in opcoes:
          raise ValueError("Classificação inválida, Use: L, 10, 12, 14, 16 ou 18")
        return valor