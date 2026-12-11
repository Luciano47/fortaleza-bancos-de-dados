"""Cofre Fortaleza no MySQL/MariaDB. pip install mysql-connector-python
Uso: MYSQL_URL=mysql://usuario:senha@host/banco python3 cofre_mysql.py"""
import os, sys
from urllib.parse import urlparse
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from fortaleza import cifrar, decifrar
import mysql.connector

class CofreMySQL:
    def __init__(self, url=None):
        u = urlparse(url or os.environ['MYSQL_URL'])
        self.db = mysql.connector.connect(
            host=u.hostname, port=u.port or 3306, user=u.username,
            password=u.password, database=u.path.lstrip('/'))
        c = self.db.cursor()
        c.execute('CREATE TABLE IF NOT EXISTS cofre '
                  '(chave VARCHAR(255) PRIMARY KEY, pacote TEXT NOT NULL)')
        self.db.commit()
    def guardar(self, senha, chave, valor):
        c = self.db.cursor()
        c.execute('INSERT INTO cofre VALUES (%s,%s) '
                  'ON DUPLICATE KEY UPDATE pacote=VALUES(pacote)',
                  (chave, cifrar(senha, valor)))
        self.db.commit()
    def ler(self, senha, chave):
        c = self.db.cursor()
        c.execute('SELECT pacote FROM cofre WHERE chave=%s', (chave,))
        linha = c.fetchone()
        return decifrar(senha, linha[0]) if linha else None
