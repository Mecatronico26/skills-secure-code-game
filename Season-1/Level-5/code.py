# Welcome to Secure Code Game Season-1/Level-5!

# This is the last level of our first season, good luck!

import binascii
import secrets
import hashlib
import os
import bcrypt

class Random_generator:

    # generates a random token
    def generate_token(self, length=8, alphabet=(
    '0123456789'
    'abcdefghijklmnopqrstuvwxyz'
    'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    )):
        # secrets usa el generador criptografico del sistema operativo
        return ''.join(secrets.choice(alphabet) for _ in range(length))

    # generates salt
    def generate_salt(self, rounds=12):
        # bcrypt.gensalt toma 16 bytes de os.urandom; la version anterior usaba
        # random con solo 10 simbolos posibles por caracter.
        return bcrypt.gensalt(rounds)

class SHA256_hasher:

    # produces the password hash by combining password + salt because hashing
    def password_hash(self, password, salt):
        # bcrypt directo: es lento y con sal a proposito (bcrypt usa hasta 72 bytes)
        password_hash = bcrypt.hashpw(password.encode(), salt)
        return password_hash.decode('ascii')

    # verifies that the hashed password reverses to the plain text version on verification
    def password_verification(self, password, password_hash):
        password_hash = password_hash.encode('ascii')
        return bcrypt.checkpw(password.encode(), password_hash)

class MD5_hasher:

    # same as above but using a different algorithm to hash which is MD5
    # MD5 es rapido y sin sal: vulnerable a fuerza bruta y tablas arcoiris.
    # Se conserva el nombre de la clase por compatibilidad, pero usa bcrypt.
    def password_hash(self, password):
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode('ascii')

    def password_verification(self, password, password_hash):
        return bcrypt.checkpw(password.encode(), password_hash.encode('ascii'))

# a collection of sensitive secrets necessary for the software to operate
PRIVATE_KEY = os.environ.get('PRIVATE_KEY')
PUBLIC_KEY = os.environ.get('PUBLIC_KEY')
# el secreto ya no queda escrito en el codigo: se lee del entorno
SECRET_KEY = os.environ.get('SECRET_KEY')
PASSWORD_HASHER = 'SHA256_hasher'


# Contribute new levels to the game in 3 simple steps!
# Read our Contribution Guideline at github.com/skills/secure-code-game/blob/main/CONTRIBUTING.md