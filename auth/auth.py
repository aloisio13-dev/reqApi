  # app.py
from flask import Flask, request, jsonify
from flask import Flask
app = Flask(__name__)
from functools import wraps     
# Função de autenticação
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token or token != "Bearer meu_token_secreto":
            return jsonify({"message": "Token inválido"}), 401
        return f(*args, **kwargs)
    return decorated





