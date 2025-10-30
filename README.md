# reqApi

Uma API simples feita com Flask que retorna o ID do item e uma query opcional.

## Como usar

1. Instale as dependências:

# 🛒 reqApi

API RESTful para gerenciamento de produtos por categoria, com autenticação via token e documentação Swagger.

## 🚀 Tecnologias
- Flask
- Flasgger (Swagger)
- MySQL
- JWT (token_required)

## 📦 Endpoints

### Inserir produto
`POST /products/<categoria>`

```json
{
  "nome": "Detergente",
  "preco": 2.99
}
