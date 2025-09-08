# Sistema de Pedidos e Estoque

## Visão do Domínio
Aplicação para gerenciar produtos, estoque e pedidos. Regras centrais (versão inicial):
- Não vender sem estoque.
- Descontos progressivos por faixa de quantidade.
- Registro de movimentações de estoque (entrada/saída).

## Arquitetura
- **API**: Django + Django REST Framework
- **Front**: React (Create React App)
- **Banco (dev inicial)**: SQLite (fácil de rodar). Futuro: PostgreSQL/MySQL.

## Estrutura
sistema-pedidos-estoque/
├─ api/ # Django (backend)
├─ frontend/ # React (frontend)
├─ docs/ # Documentação adicional
├─ requirements.txt
├─ .gitignore
└─ README.md

shell
Copiar código

## Como Rodar (dev)
### Backend
```bash
cd api
python manage.py migrate
python manage.py runserver
Frontend
bash
Copiar código
cd frontend
npm start

Equipe:

Paulo — GitHub: @Polecki

