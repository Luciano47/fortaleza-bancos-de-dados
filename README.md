# Cofre Fortaleza em todos os bancos de dados 🏰🗄️

O banco guarda **só o pacote cifrado** da Fortaleza — nem quem tem
acesso ao banco lê sem a senha. Mesmo protocolo ponta a ponta
(256 bits, PBKDF2 200 mil iterações, detecção de adulteração).

| Banco | Arquivo | Driver |
|---|---|---|
| SQLite | `cofre_banco.py` | biblioteca padrão |
| PostgreSQL | `postgresql/cofre_postgres.py` | `pip install psycopg2-binary` |
| MySQL / MariaDB | `mysql/cofre_mysql.py` | `pip install mysql-connector-python` |
| MongoDB | `mongodb/cofre_mongo.py` | `pip install pymongo` |
| Redis | `redis/cofre_redis.py` | `pip install redis` |

Todos com a mesma interface: `guardar(senha, chave, valor)` e
`ler(senha, chave)`.

## Teste (SQLite, sem instalar nada)
```bash
python3 cofre_banco.py --teste
```
Prova: lê de volta, banco não guarda texto puro, senha errada é
recusada, chave inexistente retorna `None`, sobrescrita funciona.

## Subir os outros bancos no Docker
```bash
docker compose up -d   # postgres, mysql, mongodb, redis
```

Projeto principal: https://github.com/Luciano47/fortaleza-criptografia
Licença MIT.
