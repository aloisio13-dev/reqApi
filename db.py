import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="seu_usuario",
        password="sua_senha",
        database="market_db"
    )

def inserir_pedidos():
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO pedidos (cliente_id, data_pedido) VALUES (%s, %s)"
    valores = [
        (1, '2025-10-28'),
        (2, '2025-10-29')
    ]
    cursor.executemany(query, valores)
    conn.commit()
    cursor.close()
    conn.close()
    print("Pedidos inseridos com sucesso!")

inserir_pedidos()


