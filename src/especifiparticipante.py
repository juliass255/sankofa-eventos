# --- PB12: CONSULTAR DETALHES DE UM EVENTO ESPECÍFICO (PARTICIPANTE) ---
    def consultar_evento_participante(self, codigo: str) -> str:
        if not codigo or not codigo.strip():
            raise ValueError("Informe o código do evento para consulta.")

        evento = self._buscar_evento(codigo)
        vagas = evento.vagas_disponiveis()

        if evento.capacidade_maxima == 0:
            situacao_vagas = "Sem vagas disponíveis (capacidade máxima: 0)"
        elif evento.possui_vagas():
            situacao_vagas = f"Vagas disponíveis: {vagas}/{evento.capacidade_maxima}"
        else:
            situacao_vagas = f"Esgotado (0/{evento.capacidade_maxima} vagas)"

        return (
            f"=== DETALHES DO EVENTO ===\n"
            f"{evento.obter_dados_basicos()}\n"
            f"Informações específicas: {evento.obter_detalhes()}\n"
            f"Disponibilidade: {situacao_vagas}"
        )
