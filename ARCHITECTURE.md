# Arquitetura do Sistema de Gestão de Estoque Automotivo

Este documento detalha a arquitetura, modelagem de banco de dados e plano de implementação do sistema.

## 1. Stack Tecnológica Escolhida

### Backend: FastAPI (Python 3.11+)
- **Por que?** Alta performance (async), documentação Swagger automática, tipagem forte com Pydantic e vasta gama de bibliotecas.
- **ORM:** SQLAlchemy 2.0 (Assíncrono) para consultas complexas e integridade.
- **Migrações:** Alembic.
- **Autenticação:** OAuth2 com JWT (Stateless).

### Frontend: Next.js 14+ (React)
- **Por que?** SSR para performance, App Router para rotas robustas, Tailwind CSS para UI rápida e Shadcn UI para componentes profissionais e acessíveis.
- **Gerenciamento de Estado:** React Query (TanStack Query) para sincronização de dados com a API.
- **Formulários:** React Hook Form com Zod para validação.

### Banco de Dados: PostgreSQL 15+
- **Por que?** Robustez relacional indispensável para controle de estoque e auditoria.

### Infraestrutura: Docker & Docker Compose
- Ambientes isolados para Backend, Frontend e DB.

---

## 2. Modelagem do Banco de Dados (Entidades)

### Autenticação e Usuários
- **users**: id, email, password_hash, full_name, role (ADMIN, MANAGER, SELLER), is_active, created_at, updated_at.

### Auxiliares de Peças
- **categories**: id, name, parent_id (auto-relacionamento), description.
- **brands**: id, name.
- **manufacturers**: id, name (fabricante da peça).

### Veículos (Compatibilidade)
- **vehicle_types**: id, name (Ex: Carro, Moto, Caminhão, Máquina Agrícola).
- **vehicle_brands**: id, name, type_id.
- **vehicle_models**: id, name, brand_id.

### Fornecedores
- **suppliers**: id, legal_name, trade_name, cnpj_cpf, phone, email, address, city, state, observations, is_active.

### Peças (Core)
- **parts**: id, name, description, sku, manufacturer_code, oem_code, category_id, brand_id, manufacturer_id, unit, location, min_qty, max_qty, quantity (cache), average_cost, sale_price, profit_margin, image_url, ncm, weight, dimensions, is_active, created_at, updated_at.

### Relacionamentos M:N
- **part_vehicles**: id, part_id, vehicle_model_id, year_start, year_end, engine, version, observations (Compatibilidade).
- **supplier_part_prices**: id, supplier_id, part_id, cost_price, lead_time, last_quote_date, is_main (Preços por fornecedor).

### Movimentações e Vendas
- **stock_movements**: id, part_id, user_id, type (IN/OUT specific codes), quantity, unit_cost, total_value, supplier_id, customer_id, observation, created_at.
- **sales**: id, user_id, total_value, discount, net_profit, status, created_at.
- **sale_items**: id, sale_id, part_id, quantity, unit_price, cost_price_at_time.

### Auditoria
- **audit_logs**: id, user_id, table_name, record_id, action (CREATE, UPDATE, DELETE), old_data, new_data, created_at.

---

## 3. Plano de Implementação

1.  **Etapa 1: Infraestrutura (Docker e Boilerplate)**
    - Configurar `docker-compose.yml` e Dockerfiles base.
    - Estruturar pastas `/backend` e `/frontend`.

2.  **Etapa 2: Backend - Base e Autenticação**
    - Configurar SQLAlchemy e Alembic.
    - Implementar JWT e endpoints de Login/Cadastro/Perfil.
    - Criar Middleware de auditoria básica.

3.  **Etapa 3: Backend - Cadastros de Apoio e Peças**
    - CRUDs de Categorias, Marcas, Fabricantes e Veículos.
    - Implementar o Core de Peças com filtros avançados.
    - Lógica de compatibilidade e preços por fornecedor.

4.  **Etapa 4: Backend - Movimentação e Vendas**
    - Fluxo de entrada (compra/ajuste) e saída (venda/perda).
    - Validação de estoque mínimo e preços de venda vs custo.
    - Endpoints para Dashboard (Agregações SQL).

5.  **Etapa 5: Frontend - Base e Layout**
    - Setup Next.js, Tailwind e Shadcn UI.
    - Implementar Layout com Menu Lateral e Auth Guards.
    - Dashboard visual com Gráficos (Recharts).

6.  **Etapa 6: Frontend - Telas e Integração**
    - Formulários de Cadastro com validação Zod.
    - Tabelas paginadas com filtros dinâmicos.
    - Modais para rápida movimentação de estoque.

7.  **Etapa 7: Finalização e Seed**
    - Scripts de população do banco para teste.
    - Documentação técnica final.
