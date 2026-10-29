import os


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-caronauvv")

    # SQLite para desenvolvimento local: o arquivo e criado em instance/caronauvv.db.
    # Em producao (Render/Railway) basta definir DATABASE_URL com o PostgreSQL.
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///caronauvv.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Validade do token de login (segundos). Padrao: 7 dias.
    TOKEN_MAX_AGE = int(os.getenv("TOKEN_MAX_AGE", 7 * 24 * 60 * 60))

    DEBUG = True


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
