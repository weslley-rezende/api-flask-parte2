# API de Gestão de Condomínios (Flask) — Parte 2

Evolução da API criada na Parte 1, aplicando melhorias vistas em aula:
- CRUD completo (Create, Read, Update, Delete)
- IDs únicos com UUID
- Armazenamento em memória em módulo separado (db.py)
- requirements.txt, .gitignore e documentação

## ✅ Tecnologias
- Python 3
- Flask
- Postman / Thunder Client (testes)

## 📁 Estrutura
```
api-flask/
├── app.py
├── db.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ▶️ Como executar

### 1) Baixar e entrar na pasta do projeto
Se você baixou o zip:
```bash
cd api-flask
```

### 2) (Opcional) Criar e ativar venv
```bash
python -m venv venv
```

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

### 3) Instalar dependências
```bash
pip install -r requirements.txt
```

### 4) Rodar a API
```bash
python app.py
```

Base URL:
```
http://127.0.0.1:5000
```

---

## 📌 Endpoints

### ✅ Teste da API
**GET /**
- Retorna status da API

### 1) Criar condomínio
**POST /condominios**

Body (JSON):
```json
{
  "nome": "Condomínio Central",
  "endereco": "Rua A, 100",
  "quantidade_unidades": 40
}
```

### 2) Listar condomínios
**GET /condominios**

### 3) Buscar por ID
**GET /condominios/<id>**

### 4) Atualizar por ID
**PUT /condominios/<id>**

Body (JSON) (parcial ou total):
```json
{
  "quantidade_unidades": 60
}
```

### 5) Remover por ID
**DELETE /condominios/<id>**

---

## 🧪 Exemplos com cURL

Criar:
```bash
curl -X POST http://127.0.0.1:5000/condominios \
  -H "Content-Type: application/json" \
  -d "{\"nome\":\"Condomínio Central\",\"endereco\":\"Rua A, 100\",\"quantidade_unidades\":40}"
```

Listar:
```bash
curl http://127.0.0.1:5000/condominios
```

Buscar por ID:
```bash
curl http://127.0.0.1:5000/condominios/COLE_O_ID_AQUI
```

Atualizar:
```bash
curl -X PUT http://127.0.0.1:5000/condominios/COLE_O_ID_AQUI \
  -H "Content-Type: application/json" \
  -d "{\"quantidade_unidades\":60}"
```

Remover:
```bash
curl -X DELETE http://127.0.0.1:5000/condominios/COLE_O_ID_AQUI
```

---

## ⚠️ Observação importante
Os dados ficam em memória (db.py). Ao reiniciar a API, os dados são perdidos.
