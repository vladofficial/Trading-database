import os
import random
from datetime import datetime, timedelta
from faker import Faker
import psycopg2
from dotenv import load_dotenv
import json
from enums import *
from constants import *


def seed_unusual_effects(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM unusual_effects")
    result = cursor.fetchone()[0]
    if result > 0:
        return
    

    for i in range(real_unusual_effect_count): 
        name = " ".join(fake.words(random.randint(1, 5)))
        gif_URL = fake.image_url()

        cursor.execute("""
            INSERT INTO unusual_effects (effect_name, gif_URL)
            VALUES (%s, %s)""", (name, gif_URL))
        
    conn.commit()

def seed_war_paints(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM war_paints")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    for i in range(count):
        name = " ".join(fake.words(random.randint(1, 3)))
        image_URL = fake.image_url()

        cursor.execute("""
            INSERT INTO war_paints (war_paint_name, image_URL)
            VALUES (%s, %s)""", (name, image_URL))
        
    conn.commit()
            
def seed_strange_parts(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM strange_parts")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    for i in range(count): 
        part_name = " ".join(fake.words(random.randint(1, 3)))
        part_description = " ".join(fake.words(random.randint(1, 10)))
        icon_URL = fake.image_url()

        cursor.execute("""
            INSERT INTO strange_parts (part_name, part_description, icon_URL)
            VALUES (%s, %s, %s)""", (part_name, part_description, icon_URL))
        
    conn.commit()
        

def call_all(conn, count):
    seed_unusual_effects(conn, real_unusual_effect_count)
    seed_war_paints(conn, real_war_paint_count)
    seed_strange_parts(conn, real_strange_part_count)