"""Cofre Fortaleza no PostgreSQL. pip install psycopg2-binary
Uso: DATABASE_URL=postgresql://... python3 cofre_postgres.py"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from fortaleza import cifrar, decifrar
import psycopg2

class CofrePostgres:
    def __init__(self, url=None):
        self.db = psycopg2.connect(url or os.environ['DATABASE_URL'])
        with self.db.cursor() as c:
            c.execute('CREATE TABLE IF NOT EXISTS cofre '
                      '(chave TEXT PRIMARY KEY, pacote TEXT NOT NULL)')
        self.db.commit()
    def guardar(self, senha, chave, valor):
        with self.db.cursor() as c:
            c.execute('INSERT INTO cofre VALUES (%s,%s) '
                      'ON CONFLICT (chave) DO UPDATE SET pacote=EXCLUDED.pacote',
                      (chave, cifrar(senha, valor)))
        self.db.commit()
    def ler(self, senha, chave):
        with self.db.cursor() as c:
            c.execute('SELECT pacote FROM cofre WHERE chave=%s', (chave,))
            linha = c.fetchone()
        return decifrar(senha, linha[0]) if linha else None
