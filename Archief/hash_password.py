
import mysql.connector
import os
from argon2 import PasswordHasher
from getpass import getpass
from dotenv import load_dotenv

load_dotenv(".env")

password = getpass("Geef je huidige wachtwoord in: ")

hasher = PasswordHasher()
hashed_password = hasher.hash(password)

connection = mysql.connector.connect(
    host=os.environ["PARTYGAME_DB_HOST"],
    port=int(os.environ.get("PARTYGAME_DB_PORT", 3306)),
    user=os.environ["PARTYGAME_DB_USER"],
    password=os.environ["PARTYGAME_DB_PASSWORD"],
    database=os.environ["PARTYGAME_DB_NAME"]
)

cursor = connection.cursor()

cursor.execute(
    """
    UPDATE users
    SET wachtwoord = %s
    WHERE id = 1
    """,
    (hashed_password,)
)

connection.commit()

print("Wachtwoord succesvol omgezet naar Argon2.")

cursor.close()
connection.close()
