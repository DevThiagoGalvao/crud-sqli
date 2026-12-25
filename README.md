# 🛡️ API RESTful Segura com FastAPI & PostgreSQL (Estudo de AppSec & SQL Injection)

API RESTful desenvolvida em **Python (FastAPI)**, **SQLAlchemy 2.0** e **PostgreSQL** com foco prático em segurança de aplicações (**AppSec**): modelagem de contratos de rede, prevenção contra *Mass Assignment*, mitigação de *IDOR* e demonstração prática de exploração e remediação de **SQL Injection**.

---

## 🏗️ Arquitetura e Controles de Segurança

* **Separação de Camadas:** Isolamento estrito entre modelos de banco (`models.py`), contratos de validação de entrada/saída (`schemas.py` com Pydantic) e regras de roteamento (`main.py`).
* **Prevenção contra Mass Assignment:** Uso de schemas dedicados (`ProdutoCreate` e `ProdutoUpdate`), impedindo que clientes manipulem flags internas como `secreto` ou chaves primárias.
* **Mitigação de IDOR e Vazamento de Dados:** Filtragem obrigatória (`secreto == False`) nas queries de leitura, atualização e exclusão, combinada com `response_model` para omitir metadados sensíveis nas respostas JSON.
* **Proteção contra SQL Injection:** Uso de queries parametrizadas (*Prepared Statements* / *Bind Parameters*) via SQLAlchemy ORM.

---

## 🔬 Laboratório Prático: SQL Injection (Ataque vs. Defesa)

Durante o desenvolvimento, foi criada uma rota isolada utilizando concatenação de strings (`f"SELECT ... WHERE nome = '{nome}' AND secreto = false"`) para validar o comportamento da aplicação sob ataque via **Burp Suite Repeater**.

### 1. Exploração (Rota Vulnerável)
Injetando o payload booleano `' OR 1=1--` no parâmetro `nome`, a condição `AND secreto = false` foi comentada, expondo registros confidenciais armazenados no PostgreSQL:


### 2. Remediação (SQLAlchemy ORM)
Na rota blindada (`/produtos/buscar-seguro`), o mesmo payload é tratado como dado literal pelo driver `psycopg`, retornando `[]` sem expor registros internos.

---

## 🚀 Endpoints da API

| Método | Rota | Descrição | Status Codes |
| :--- | :--- | :--- | :--- |
| `POST` | `/produtos` | Cadastra um novo produto público | `201`, `422` |
| `GET` | `/produtos` | Lista todos os produtos públicos | `200` |
| `GET` | `/produtos/buscar-seguro` | Busca produtos por nome via query parametrizada | `200` |
| `PUT` | `/produtos/{produto_id}` | Atualiza parcialmente um produto existente | `200`, `404` |
| `DELETE` | `/produtos/{produto_id}` | Remove um produto público do banco | `204`, `404` |

---

## ⚙️ Como Executar Localmente

1. **Clone o repositório e ative o ambiente virtual:**
   ```bash
   git clone git@github.com:SEU-USUARIO/crud-sqli.git
   cd crud-sqli
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt