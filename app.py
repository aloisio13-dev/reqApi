from flask import Flask, jsonify, request
from flasgger import Swagger
from auth.auth import token_required
from db import get_connection

app = Flask(__name__)
app.config['SWAGGER'] ={ 
    'title': 'Market API',
    'uiversion': 3
}
swagger = Swagger(app)

# Rota para inserir item em uma tabela específica
@app.route('/products/<string:categoria>', methods=['POST'])
def insert_product(categoria):
    """
    Insere um produto em uma das categorias.
    ---
    parameters:
      - name: categoria
        in: path
        type: string
        required: true
        description: Nome da tabela (ex: product_limpz)
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            nome:
              type: string
              example: "Detergente"
            preco:
              type: number
              example: 2.99
    responses:
      201:
        description: Produto inserido com sucesso
    """
    data = request.get_json()
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"INSERT INTO {categoria} (nome, preco) VALUES (%s, %s)", (data['nome'], data['preco']))
    conn.commit()
    cursor.close()
    conn.close()
    return jsonify({"message": f"Produto inserido em {categoria}!", "data": data}), 201

# Rota para consultar produtos de uma categoria
@app.route('/products/<string:categoria>', methods=['GET'])
def get_products(categoria):
    """
    Retorna todos os produtos de uma categoria.
    ---
    parameters:
      - name: categoria
        in: path
        type: string
        required: true
        description: Nome da tabela (ex: product_limpz)
    responses:
      200:
        description: Lista de produtos
    """
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(f"SELECT * FROM {categoria}")
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(produtos)

# Rota protegida
@app.route('/protegido')
@token_required
def protegido():
    return jsonify({"message": "Acesso autorizado!"})

if __name__ == '__main__':
    app.run(debug=True)
