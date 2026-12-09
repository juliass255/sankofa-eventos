class ConsultaEventos:
    def consultar_dados_basicos(self, codigo_evento: str) -> str:
        raise NotImplementedError("Método deve ser implementado.")

    def consultar_vagas(self, codigo_evento: str) -> int:
        raise NotImplementedError("Método deve ser implementado.")

    def possui_vagas(self, codigo_evento: str) -> bool:
        raise NotImplementedError("Método deve ser implementado.")
