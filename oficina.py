from src.evento import Evento


class Oficina(Evento):

    def __init__(self, codigo, titulo, data_realizacao, tema, instrutor, horas_praticas,
                 duracao=0, capacidade_maxima=0):
        super().__init__(codigo, titulo, data_realizacao, duracao, capacidade_maxima)
        self._tema = tema.strip()
        self._instrutor = instrutor.strip()
        self._horas_praticas = horas_praticas

    def get_tema(self):
        return self._tema

    def get_instrutor(self):
        return self._instrutor

    def get_horas_praticas(self):
        return self._horas_praticas

    def validar_dados(self):
        if not super().validar_dados():
            return False
        if self._tema == "" or self._instrutor == "":
            return False
        if not self._quantidade_valida(self._horas_praticas):
            return False
        return True

    def obter_categoria(self):
        return "Oficina"

    def obter_detalhes(self):
        return (f"Categoria: {self.obter_categoria()}\n"
                f"Tema: {self._tema}\n"
                f"Instrutor responsável: {self._instrutor}\n"
                f"Horas de atividades práticas: {self._horas_praticas}h")

    def calcular_custo(self):
        return self._horas_praticas * 120.0
