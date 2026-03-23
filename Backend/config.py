import os
from dotenv import load_dotenv

load_dotenv()

# SSH
SSH_HOST = os.getenv("SSH_HOST")
SSH_PORT = int(os.getenv("SSH_PORT", 22))
SSH_USER = os.getenv("SSH_USER")
SSH_PASSWORD = os.getenv("SSH_PASSWORD")
SSH_PKEY_PATH = os.getenv("SSH_PKEY_PATH")

# Database
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_USER = os.getenv("DB_USER", "tuleto")
DB_PASSWORD = os.getenv("DB_PASSWORD", "123abc")
DB_NAME = os.getenv("DB_NAME", "tuleto")