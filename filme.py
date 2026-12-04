

class Filme:
    def __init__(self, titulo, genero, duracao, ano, classificacao):
        self._titulo = self._validar_string(titulo, "titulo")
        self._genero = self._validar_string(genero, "genero")
        self._duracao = self._validar_int(duracao, "duracao")
        self._ano = self._validar_int(ano, "ano")
        self._classificacao = self._validar_classificacao(classificacao)

#=========================================================================================#
        # Validação

    @staticmethod
    def _validar_string(valor, atributo):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError(f"O atributo '{atributo}' deve ser um texto não vazio")
        return valor.strip()

    @staticmethod
    def _validar_int(valor, atributo):
        if type(valor) is not int or valor <= 0:
            raise ValueError(f"O atributo '{atributo}' deve ser um número inteiro positivo")
        return valor

    @staticmethod
    def _validar_classificacao(valor):
        opcoes = ("L", "10", "12", "14", "16", "18")

        if not isinstance(valor, str) or valor not in opcoes:
            raise ValueError("Classificação inválida, Use: L, 10, 12, 14, 16 ou 18")
        return valor


#=========================================================================================#
    # Propriedades de leitura (@property)

    @property
    def titulo(self):
        return self._titulo

    @property
    def genero(self):
        return self._genero

    @property
    def duracao(self):
        return self._duracao

    @property
    def ano(self):
        return self._ano

    @property
    def classificacao(self):
        return self._classificacao


    #=========================================================================================#
    # Representação textual do objeto (__str__)

    def __str__(self):
        horas = self._duracao // 60
        minutos = self._duracao % 60
        return f"{self._titulo} ({self._ano}) - {self._genero} - {self._duracao} min - Classificação: {self._classificacao}"




    # Métodos de exibição de atributos
    def mostrar_titulo(self):
        print(f"Nome do filme: {self._titulo}.")

    def mostrar_genero(self):
        print(f"Gênero: {self._genero}.")

    def mostrar_duracao(self):
        print(f"Duração: {self._duracao} minutos.")

    def mostrar_ano(self):
        print(f"Ano de lançamento: {self._ano}.")

    def mostrar_classificacao(self):
        print(f"Classificação indicativa: {self._classificacao}.")

    # Método para mostrar todas as informações
    def mostrar_detalhe(self):
        self.mostrar_titulo()
        self.mostrar_genero()
        self.mostrar_duracao()
        self.mostrar_ano()
        self.mostrar_classificacao()



    #=========================================================================================#
    # Métodos de Alterações
    
    def alterar_titulo(self, novo_titulo):
        self._titulo = self._validar_string(novo_titulo,"titulo")
        print(f"Titulo atualizado para: {self._titulo}")
  

    def alterar_genero(self, novo_genero):
        self._genero = self._validar_string(novo_genero,"genero")
        print(f"Gênero atualizado para: {self._genero}")  

    def alterar_duracao(self, nova_duracao):
        self._duracao = self._validar_string(nova_duracao,"duracao")
        print(f"Duração atualizada para: {self._duracao} minutos.")  

    def alterar_ano(self, novo_ano):
        self._ano = self._validar_string(novo_ano,"ano")
        print(f"Ano de lançamento atualizado para: {self._ano}") 


    def alterar_classificacao(self, nova_classificacao):
            self._classificacao = self._validar_string(nova_classificacao)
            print(f"Classificacao atualizada para: {self._classificacao}")
    #=========================================================================================#   