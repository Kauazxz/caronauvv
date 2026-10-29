# CaronaUVV

Plataforma web de caronas entre alunos da UVV (Universidade Vila Velha). Trabalho da disciplina
**Desenvolvimento de Sistemas para Web (CC5N)** — Ciência da Computação, noturno.

O motorista publica uma carona (bairro de saída, horário, vagas e valor do rateio), os passageiros
pedem vaga e o motorista aceita ou recusa. O telefone de cada um só aparece depois do aceite.

## Tecnologias

- **Back-end:** Python, Flask (API REST em JSON), Flask-SQLAlchemy 2.0, Flask-Migrate, Flask-CORS
- **Banco:** SQLite no desenvolvimento, PostgreSQL em produção (`DATABASE_URL`)
- **Testes:** pytest + pytest-flask
- **Front-end:** Vue 3 + Vite + axios (pasta `frontend/`, em desenvolvimento)

## Estrutura

```
backend/
  app.py                  # ponto de entrada (create_app)
  caronauvv/
    __init__.py           # Application Factory, CORS, blueprints
    config.py             # Config e TestConfig
    ext/db/               # SQLAlchemy, comandos init-db / seed-db / limpar-gps
    auth/                 # usuários, login por token, veículos
    caronas/              # caronas e solicitações de vaga
    avaliacoes/           # avaliações, tags e pagamentos (Pix)
    notificacoes/
    seguranca/            # alertas, link da família, denúncias
    admin/                # buscas e configurações
  migrations/             # Flask-Migrate (Alembic)
  scripts/                # geração da documentação do banco
  tests/
docs/
  CaronaUVV_MVP.docx      # documento do MVP
  banco_de_dados.md       # diagrama ER (Mermaid) e dicionário de dados
  banco.dbml              # diagrama para o dbdiagram.io
  schema_postgresql.sql   # esquema para PostgreSQL
```

## Como rodar

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/Mac: source .venv/bin/activate
pip install -e .[dev,test]

flask --app app.py db upgrade    # cria instance/caronauvv.db
flask --app app.py seed-db       # dados de exemplo (senha de todos: 123456)
flask --app app.py run           # API em http://localhost:5000/api/health
pytest                           # testes
```

Tarefas com invoke: `invoke createdb`, `invoke seed`, `invoke resetdb`, `invoke docsdb`, `invoke test`.

Usuários de exemplo: `admin@uvv.br`, `kaua@uvv.br`, `lucas@uvv.br`, `ana@uvv.br`, `pedro@uvv.br`.

## API

| Recurso | Rotas |
|---|---|
| Autenticação | `POST /api/auth/cadastro`, `POST /api/auth/login`, `POST /api/auth/logout`, `GET/PUT /api/auth/me` |
| Veículos | `GET/POST /api/veiculos`, `PUT/DELETE /api/veiculos/<id>` |
| Caronas | `GET/POST /api/caronas`, `GET /api/caronas/minhas`, `GET/PUT /api/caronas/<id>`, `POST /api/caronas/<id>/cancelar` |
| Solicitações | `GET/POST /api/caronas/<id>/solicitacoes`, `GET /api/solicitacoes/minhas`, `POST /api/solicitacoes/<id>/aceitar`, `/recusar`, `/cancelar` |

Rotas protegidas usam o cabeçalho `Authorization: Bearer <token>`. Lista completa: `flask --app app.py routes`.

## Regras de negócio

- Uma carona não pode ter mais passageiros aceitos do que vagas; quando lota, fica `lotada` e sai da busca.
- O motorista não pode pedir vaga na própria carona, e o passageiro não pode pedir a mesma carona duas vezes.
- Não é possível criar carona com data/hora no passado.
- Cancelar uma carona cancela as solicitações em aberto.
- Pedido sem resposta expira 2 h antes da saída.
- O telefone só aparece entre motorista e passageiro depois que a solicitação é aceita.
- Senhas guardadas com hash (Werkzeug).

## Banco de dados

15 tabelas, documentadas em [`docs/banco_de_dados.md`](docs/banco_de_dados.md). Para ver o diagrama
visual, cole o conteúdo de [`docs/banco.dbml`](docs/banco.dbml) em [dbdiagram.io](https://dbdiagram.io).
