class Participante:

    def __init__(self, codigo, nome, email, telefone):
        self._codigo = codigo.strip()
        self._nome = nome.strip()
        self._email = email.strip()
        self._telefone = telefone.strip()

    # ---------- getters ----------
    def get_codigo(self):
        return self._codigo

    def get_nome(self):
        return self._nome

    def get_email(self):
        return self._email

    def get_telefone(self):
        return self._telefone

    # ---------- validação (HU-A07) ----------
    def validar_dados(self):
        if self._codigo == "" or self._nome == "" or self._email == "" or self._telefone == "":
            return False
        return self.email_valido()

    # Formato simples: usuario@dominio.ext, sem espaços
    def email_valido(self):
        if " " in self._email or self._email.count("@") != 1:
            return False
        partes = self._email.split("@")
        usuario = partes[0]
        dominio = partes[1]
        if usuario == "" or "." not in dominio or ".." in dominio:
            return False
        if dominio.startswith(".") or dominio.endswith("."):
            return False
        return True

    def obter_dados(self):
        return f"[{self._codigo}] {self._nome} | E-mail: {self._email} | Telefone: {self._telefone}"

    # Dois participantes são iguais quando têm o mesmo código (RN01)
    def __eq__(self, outro):
        if isinstance(outro, Participante):
            return self._codigo.lower() == outro.get_codigo().lower()
        return False

    def __str__(self):
        return self.obter_dados()
