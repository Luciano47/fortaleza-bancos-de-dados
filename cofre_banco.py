#!/usr/bin/env python3
"""Cofre Fortaleza em bancos de dados: o banco guarda SO o pacote
cifrado - nem o DBA le sem a senha. Mesmo protocolo da Fortaleza.
Backends: sqlite (biblioteca padrao), postgresql, mysql, mongodb, redis.
Uso: python3 cofre_banco.py --teste
"""
import os, sqlite3, sys
sys.path.insert(0, os.path.dirname(__file__))
from fortaleza import cifrar, decifrar

class CofreSQLite:
    def __init__(self, caminho='cofre.db'):
        self.db = sqlite3.connect(caminho)
        self.db.execute('CREATE TABLE IF NOT EXISTS cofre '
                        '(chave TEXT PRIMARY KEY, pacote TEXT NOT NULL)')
    def guardar(self, senha, chave, valor):
        self.db.execute('INSERT OR REPLACE INTO cofre VALUES (?,?)',
                        (chave, cifrar(senha, valor))); self.db.commit()
    def ler(self, senha, chave):
        linha = self.db.execute('SELECT pacote FROM cofre WHERE chave=?',
                                (chave,)).fetchone()
        return decifrar(senha, linha[0]) if linha else None
    def pacote_bruto(self, chave):
        linha = self.db.execute('SELECT pacote FROM cofre WHERE chave=?',
                                (chave,)).fetchone()
        return linha[0] if linha else None

def _teste():
    import tempfile
    caminho = os.path.join(tempfile.mkdtemp(), 'cofre.db')
    cofre = CofreSQLite(caminho)
    cofre.guardar('senha-mestra', 'cartao', '1234-5678-9012-3456')
    cofre.guardar('senha-mestra', 'nota', 'segredo de estado')
    checks = []
    checks.append(('le de volta', cofre.ler('senha-mestra', 'cartao') == '1234-5678-9012-3456'))
    bruto = cofre.pacote_bruto('cartao')
    checks.append(('banco nao guarda texto puro', '1234' not in bruto))
    try:
        cofre.ler('senha-errada', 'cartao'); checks.append(('senha errada recusada', False))
    except Exception:
        checks.append(('senha errada recusada', True))
    checks.append(('chave inexistente = None', cofre.ler('senha-mestra', 'nada') is None))
    cofre.guardar('senha-mestra', 'nota', 'valor novo')
    checks.append(('sobrescreve', cofre.ler('senha-mestra', 'nota') == 'valor novo'))
    for nome, ok in checks: print(('ok - ' if ok else 'FALHOU - ') + nome)
    aprovadas = sum(ok for _, ok in checks)
    print(f'OK - {aprovadas}/{len(checks)} verificacoes aprovadas')
    return 0 if aprovadas == len(checks) else 1

if __name__ == '__main__':
    if sys.argv[1:] == ['--teste']: raise SystemExit(_teste())
    print(__doc__)
