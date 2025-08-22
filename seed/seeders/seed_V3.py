import os
import random
from datetime import datetime, timedelta
from faker import Faker
import psycopg2
from dotenv import load_dotenv
import json
from enums import *
from constants import *

def seed_users(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    for i in range(count):
        username = fake.user_name()
        email = fake.email()
        password_hash = fake.sha256()
        registered_at = fake.date_this_century()
        wallet_id = i + 1

        cursor.execute("""
            INSERT INTO users (username, email, password_hash, registered_at, wallet_id)
            VALUES (%s, %s, %s, %s, %s)""",
            (username, email, password_hash, registered_at, wallet_id)
        )

    conn.commit()

def seed_wallets(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM wallets")
    result = cursor.fetchone()[0]
    if result > 0:
        return
    
    for i in range(count):
        owner_id = i + 1
        keys = random.randint(0, 500)
        scrap_metal = random.randint(0, 10000)
        rubles = random.randint(0, 10000)
        

        cursor.execute("""
            INSERT INTO wallets (owner_id, keys, scrap_metal, rubles, frozen_keys, frozen_metal, frozen_rubles)
            VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (owner_id, keys, scrap_metal, rubles, 0, 0, 0)
        )

    conn.commit()

def call_all(conn, count):

    seed_users(conn, count)
    seed_wallets(conn, count)