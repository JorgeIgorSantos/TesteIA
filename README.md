# AutoStock - Sistema de Gestão de Estoque Automotivo

Sistema profissional para controle de estoque e vendas de peças automotivas, compatibilidade de veículos e gestão de fornecedores.

## 🚀 Tecnologias

- **Backend:** FastAPI (Python 3.11), SQLAlchemy 2.0, Alembic, PostgreSQL.
- **Frontend:** Next.js 14 (App Router), Tailwind CSS, Lucide React.
- **DevOps:** Docker & Docker Compose.

---

## 🛠️ Como rodar o projeto

### Pré-requisitos
- Docker e Docker Compose instalados.

### Passo a passo

1. **Clonar o repositório:**
   ```bash
   git clone <repo-url>
   cd AutoStock
   ```

2. **Configurar variáveis de ambiente:**
   ```bash
   cp .env.example .env
   ```
   (Edite o arquivo `.env` se necessário, especialmente o `JWT_SECRET`).

3. **Subir os containers:**
   ```bash
   docker-compose up -d --build
   ```

4. **Rodar as migrações do banco de dados:**
   ```bash
   docker-compose exec backend alembic upgrade head
   ```

5. **Popular dados iniciais (Seed):**
   ```bash
   docker-compose exec backend python initial_data.py
   ```

---

## 🔑 Acesso ao Sistema

- **Frontend:** [http://localhost:3000](http://localhost:3000)
- **Documentação da API (Swagger):** [http://localhost:8000/docs](http://localhost:8000/docs)

### Credenciais Iniciais
- **Usuário:** `admin@autostock.com`
- **Senha:** `admin123`

---

## 📦 Estrutura do Projeto

```text
├── backend/            # API FastAPI
│   ├── app/
│   │   ├── api/        # Endpoints e dependências
│   │   ├── core/       # Configuração e Segurança
│   │   ├── models/     # Modelos SQLAlchemy
│   │   ├── schemas/    # Schemas Pydantic
│   │   └── db/         # Sessão e Inicialização
│   └── migrations/     # Migrações Alembic
├── frontend/           # Aplicação Next.js
│   ├── src/
│   │   ├── app/        # Rotas e Páginas (App Router)
│   │   ├── components/ # Componentes Reutilizáveis
│   │   ├── context/    # Contextos (Auth)
│   │   └── lib/        # API Client
├── docker/             # Dockerfiles
└── docker-compose.yml  # Orquestração
```

---

## 📖 Fluxo de Uso Recomendado

1. **Cadastros Base:** Comece cadastrando as *Categorias* (ex: Motor), *Marcas* (ex: Bosch) e *Fornecedores*.
2. **Peças:** Cadastre uma nova peça vinculando-a à categoria e marca. Defina o estoque mínimo para alertas.
3. **Entrada de Estoque:** No módulo de Estoque, registre uma "Compra" para aumentar a quantidade e definir o custo. O sistema calculará o custo médio automaticamente.
4. **Compatibilidade:** Na edição da peça, adicione os veículos compatíveis (Marca, Modelo, Ano).
5. **Vendas:** Registre vendas para baixar o estoque e visualizar o lucro em tempo real no Dashboard.

---

## ✅ Funcionalidades Implementadas

- [x] Autenticação JWT com Roles (Admin, Manager, Seller).
- [x] Dashboard com KPIs de Faturamento e Lucro.
- [x] CRUD completo de Peças e Fornecedores.
- [x] Gestão de múltiplos preços por fornecedor.
- [x] Cálculo automático de Custo Médio e Margem de Lucro.
- [x] Compatibilidade detalhada Peça x Veículo.
- [x] Histórico completo de Movimentações de Estoque.
- [x] Filtros avançados de pesquisa.
