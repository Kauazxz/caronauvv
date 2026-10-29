class ApiError(Exception):
    """
    Erro de regra de negocio levantado pelos services.
    O handler registrado em create_app() transforma em JSON:
        {"error": "<mensagem>"}, status_code
    """

    def __init__(self, mensagem: str, status_code: int = 400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status_code = status_code
