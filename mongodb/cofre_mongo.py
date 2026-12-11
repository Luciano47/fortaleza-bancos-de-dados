"""Cofre Fortaleza no MongoDB. pip install pymongo
Uso: MONGODB_URL=mongodb://localhost:27017 python3 cofre_mongo.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from fortaleza import cifrar, decifrar
from pymongo import MongoClient

class CofreMongo:
    def __init__(self, url=None):
        cliente = MongoClient(url or os.environ.get('MONGODB_URL', 'mongodb://localhost:27017'))
        self.colecao = cliente['fortaleza']['cofre']
    def guardar(self, senha, chave, valor):
        self.colecao.update_one({'_id': chave},
                                {'$set': {'pacote': cifrar(senha, valor)}}, upsert=True)
    def ler(self, senha, chave):
        doc = self.colecao.find_one({'_id': chave})
        return decifrar(senha, doc['pacote']) if doc else None
