from flask import Flask

from .config import Config
from .errors import ApiError
from .extensions import cors, migrate
from .ext.db import db
from .ext.db import init_app as init_db
from .ext.db import register_models


# ==========================================================
# APPLICATION FACTORY
# ==========================================================
def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # ----------------------------------------------------------
    # Banco de dados
    # ----------------------------------------------------------
    init_db(app)
    register_models()
    # render_as_batch: o SQLite nao tem ALTER TABLE completo; o Alembic recria a tabela
    migrate.init_app(app, db, render_as_batch=True)

    # ----------------------------------------------------------
    # CORS para o frontend Vue 3 (Vite em localhost:5173)
    # ----------------------------------------------------------
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # ----------------------------------------------------------
    # Blueprints (um por modulo)
    # ----------------------------------------------------------
    from .auth import init_app as init_auth
    from .caronas import init_app as init_caronas
    init_auth(app)
    init_caronas(app)

    # ----------------------------------------------------------
    # Erros de regra de negocio -> JSON
    # ----------------------------------------------------------
    @app.errorhandler(ApiError)
    def handle_api_error(erro):
        return {"error": erro.mensagem}, erro.status_code

    @app.get("/api/health")
    def health():
        return {"status": "ok", "message": "CaronaUVV API is running"}

    return app
