# ademir_breno_lucio

## FastAPI Project - Rodando a API

### Requisitos

- Python 3.10+
- pip

### Instalação

1. Acesse a pasta do projeto:
   ```bash
   cd fastapi
   ```

2. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

### Rodando o Servidor

#### Desenvolvimento (uvicorn)

```bash
uvicorn main:app --port 8000 --reload
```

A API estará disponível em `http://127.0.0.1:8000`

#### Documentação Interativa

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

### Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/health` | Verifica se a API está saudável |
| POST | `/auth/token` | Autenticação e geração de token JWT |
| POST | `/predict` | Endpoint de predição (requer autenticação) |

### Testando com cURL

```bash
# Health check
curl http://127.0.0.1:8000/health

# Obter token de autenticação
curl -X POST "http://127.0.0.1:8000/auth/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin"
```

### Estrutura do Projeto

- `main.py` - Ponto de entrada da aplicação FastAPI
- `routes/` - Rotas da API (auth, predict)
- `security/` - Helpers de autenticação JWT
- `models/` - Modelos de dados
- `requirements.txt` - Dependências Python