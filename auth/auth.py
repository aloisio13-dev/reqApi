from functools import wraps
from flask import request, jsonify

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('x-access-token')
        if not token or token != "seu_token_secreto":
            return jsonify({'message': 'Token inválido ou ausente'}), 401
        return f(*args, **kwargs)
    return decorated
from functools import wraps
from flask import request, jsonify

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('x-access-token')
        if not token or token != "seu_token_secreto":
            return jsonify({'message': 'Token inválido ou ausente'}), 401
        return f(*args, **kwargs)
    return decorated
