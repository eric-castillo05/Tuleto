import pymysql
from contextlib import contextmanager

from sshtunnel import SSHTunnelForwarder

from config import *

def build_tunnel_config():
    config = {
        "ssh_address_or_host": (SSH_HOST, SSH_PORT),
        "ssh_username": SSH_USER,
        "remote_bind_address": (DB_HOST, DB_PORT),
    }
    if SSH_PKEY_PATH:
        config["ssh_pkey"] = SSH_PKEY_PATH
    else:
        config["ssh_password"] = SSH_PASSWORD
    return config



def get_db_connection(local_port):
    return pymysql.connect(
        host="127.0.0.1",
        port=local_port,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME,
        cursorclass=pymysql.cursors.DictCursor,
    )


@contextmanager
def get_db():
    """"Context manager: abre tunnel + conexión, los cierra al salir."""
    with SSHTunnelForwarder(**build_tunnel_config()) as tunnel:
        conn = get_db_connection(tunnel.local_bind_port)
        try:
            yield conn
        finally:
            conn.close()
