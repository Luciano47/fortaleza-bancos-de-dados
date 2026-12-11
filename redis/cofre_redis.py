"""Cofre Fortaleza no Redis. pip install redis
Uso: REDIS_URL=redis://localhost:6379 python3 cofre_redis.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from fortaleza import cifrar, decifrar
import redis

class CofreRedis:
    def __init__(self, url=None):
        self.db = redis.from_url(url or os.environ.get('REDIS_URL', 'redis://localhost:6379'),
                                 decode_responses=True)
    def guardar(self, senha, chave, valor):
        self.db.set(f'cofre:{chave}', cifrar(senha, valor))
    def ler(self, senha, chave):
        pacote = self.db.get(f'cofre:{chave}')
        return decifrar(senha, pacote) if pacote else None
