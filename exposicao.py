from src.evento import Evento


class Exposicao(Evento):

    def __init__(self, codigo, titulo, data_realizacao, quantidade_salas, quantidade_obras,
                 duracao=0, capacidade_maxima=0):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self._quantidade_salas = quantidade_salas
        self._quantidade_obras = quantidade_obras

    def get_quantidade_salas(self):
        return self._quantidade_salas

    def get_quantidade_obras(self):
        return self._quantidade_obras

    # Reaproveita a validação da superclasse e acrescenta a sua
    def validar_dados(self):
        if not super().validar_dados():
            return False
        if not self._quantidade_valida(self._quantidade_salas):
            return False
        if not self._quantidade_valida(self._quantidade_obras):
            return False
        return True

    def obter_categoria(self):
        return "Exposição"

    def obter_detalhes(self):
        return (f"Categoria: {self.obter_categoria()}\n"
                f"Salas utilizadas: {self._quantidade_salas}\n"
                f"Obras expostas: {self._quantidade_obras}")

    def calcular_custo(self):
        return self._quantidade_salas * 500.0 + self._quantidade_obras * 100.0
