class Participante:
    def __init__(self, codigo: str, nome: str, email: str, telefone: str):
        self._codigo = codigo.strip()
        self._nome = nome.strip()
        self._email = email.strip()
        self._telefone = telefone.strip()

    # --- PROPRIEDADES (somente leitura) ---
    @property
    def codigo(self) -> str:
        return self._codigo

    @property
    def nome(self) -> str:
        return self._nome

    @property
    def email(self) -> str:
        return self._email

    @property
    def telefone(self) -> str:
        return self._telefone

    # --- PB13 / HU-A07: todos os campos obrigatórios e e-mail válido ---
    def validar_dados(self) -> bool:
        if not self._codigo or not self._nome or not self._email or not self._telefone:
            return False
        return self.email_valido()

    def email_valido(self) -> bool:
        # Formato simples: algo@algo.algo, sem espaços
        if " " in self._email or self._email.count("@") != 1:
            return False
        usuario, dominio = self._email.split("@")
        if usuario == "" or "." not in dominio:
            return False
        return not dominio.startswith(".") and not dominio.endswith(".")

    def obter_dados(self) -> str:
        return f"[{self._codigo}] {self._nome} | E-mail: {self._email} | Telefone: {self._telefone}"

    # --- SOBRECARGA DE OPERADORES ---
    def __eq__(self, outro) -> bool:
        # Dois participantes são iguais quando têm o mesmo código (RN01)
        if isinstance(outro, Participante):
            return self._codigo.lower() == outro.codigo.lower()
        return False

    def __hash__(self) -> int:
        return hash(self._codigo.lower())

    def __str__(self) -> str:
        return self.obter_dados()
