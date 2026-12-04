import csv
from filme import filme


def __init__(self):
    self.filmes = []
    self.visualizacoes = {}
    self.minha_lista = []  


    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    # =========================================================================
    # Lista
    def adicionar_a_lista(self, filme):
        if filme not in self.filmes or filme in self.minha_lista:
            return False

        self.minha_lista.append(filme)
        return True

    def remover_da_lista(self, filme):
        if filme not in self.minha_lista:
            return False

        self.minha_lista.remove(filme)
        return True

    # =========================================================================
    # Duplicidade
    def verificar_duplicidade(self, filme):
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme")

        for cadastrado in self.filmes:
            if (self._normalizar(cadastrado.titulo) == self._normalizar(filme.titulo) and
                    cadastrado.ano == filme.ano):
                return True
        return False

   
    # Adicionar e remover
    def adicionar_filme(self, filme):
        # Validação do tipo
        if not isinstance(filme, Filme):
            raise TypeError("É necessário informar um objeto da classe Filme")

        if self.verificar_duplicidade(filme):
            print("Cadastro não realizado: filme duplicado")
            return False

        self.filmes.append(filme)
        self.visualizacoes[filme] = 0
        print(f"O filme {filme.titulo} foi adicionado ao catálogo")
        return True

    def remover_filme(self, filme):
        if filme not in self.filmes:
            print("O filme não está cadastrado no catálogo")
            return False

        
        if filme in self.minha_lista:
            self.minha_lista.remove(filme)

        self.visualizacoes.pop(filme, None)
        self.filmes.remove(filme)
        print(f"O filme {filme.titulo} foi removido do catálogo")
        return True




        
    # Visualizações
    def assistir_filme(self, filme):
        if filme not in self.filmes:
            print("O filme não está cadastrado no catálogo!")
            return False

        self.visualizacoes[filme] += 1
        print(f"Assistindo: {filme.titulo} (total de visualizações: {self.visualizacoes[filme]})")
        return True

    
    def listar_filmes(self):
        for filme in self.filmes:
            print(filme)

    def listar_minha_lista(self):
        if len(self.minha_lista) == 0:
            print("A Minha Lista está vazia!")
            return

        for filme in self.minha_lista:
            print(filme)

    # =========================================================================
    # Buscas e filtros
    def buscar_por_titulo(self, termo):
        termo = self._normalizar(termo)

        return [filme for filme in self.filmes
                if termo in self._normalizar(filme.titulo)]

    def filtrar_por_genero(self, termo):
        termo = self._normalizar(termo)

        return [filme for filme in self.filmes
                if termo in self._normalizar(filme.genero)]

    def filtrar_por_classificacao(self, classificacao):
        return [filme for filme in self.filmes
                if filme.classificacao == classificacao]

    def filtrar_por_ano(self, ano):
        return [filme for filme in self.filmes
                if filme.ano == ano]

    def filtrar_por_duracao(self, minimo, maximo):
        # A duração dos filmes já está em minutos, não precisa multiplicar por 60
        return [filme for filme in self.filmes
                if minimo <= filme.duracao <= maximo]

    # =========================================================================
    # Exportar
    def exportar_csv(self, caminho):
        with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
            escrever = csv.writer(arquivo)
            cabecalho = ["titulo", "genero", "duracao", "ano", "classificacao",
                         "visualizacoes", "na_lista"]
            escrever.writerow(cabecalho)

            for filme in self.filmes:
                if filme in self.minha_lista:
                    na_lista = 1
                else:
                    na_lista = 0

                visualizacoes = self.visualizacoes[filme]

                dados = [
                    filme.titulo,
                    filme.genero,
                    filme.duracao,
                    filme.ano,
                    filme.classificacao,
                    visualizacoes,
                    na_lista
                ]
                escrever.writerow(dados)

    # =========================================================================
    # Importar
    def importar_csv(self, caminho):
        with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
            ler = csv.DictReader(arquivo)

            for linha in ler:
                titulo = linha["titulo"]
                genero = linha["genero"]
                duracao = int(linha["duracao"])
                ano = int(linha["ano"])
                classificacao = linha["classificacao"]
                visualizacoes = int(linha.get("visualizacoes", "0"))
                na_lista = int(linha.get("na_lista", "0"))

                filme = Filme(titulo, genero, duracao, ano, classificacao)
                adicionou = self.adicionar_filme(filme)

                if adicionou:
                    self.visualizacoes[filme] = visualizacoes
                    if na_lista == 1:
                        self.adicionar_a_lista(filme)
