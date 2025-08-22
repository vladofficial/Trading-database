import os
import random
from datetime import datetime, timedelta
from faker import Faker
import psycopg2
from dotenv import load_dotenv
import json
from enums import *
from constants import *
from utility_functions import *


def seed_items(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM items")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    for i in range(count):
        item_name = " ".join(fake.words(random.randint(1, 3)))
        applicable_classes = random.sample(classes, random.randint(0, 9))
        item_type = random.choice(item_types)
        description = " ".join(fake.words(random.randint(1, 50)))
        level = random.randint(1, 100)
        image_URL = fake.image_url()
        possible_qualities = random.sample(qualities, random.randint(1, len(qualities)))

        if item_type == "TAUNT" or item_type == "WEAPON" or item_type == "COSMETIC": 
            possible_unusual_effects = [random.randint(1, real_unusual_effect_count) for _ in range(random.randint(1, 20))]
        else: 
            possible_unusual_effects = []

        if item_type == "WEAPON":
            possible_war_paints = [random.randint(1, real_war_paint_count) for _ in range(random.randint(1, 20))]
        else:
            possible_war_paints = []

        if item_type == "WEAPON":
            possible_strange_parts = [random.randint(1, real_strange_part_count) for _ in range(random.randint(1, 20))]
        else: 
            possible_strange_parts = []

        if item_type == "WEAPON": 
            weapon_slot = random.choice(weapon_slots)
        else: 
            weapon_slot = None

        cursor.execute("""
            INSERT INTO items (name, applicable_classes, type, description, level, image_URL, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts, item_weapon_slot)
            VALUES (%s, %s::class[], %s::item_type, %s, %s, %s, %s::quality[], %s, %s, %s, %s::weapon_slot)""",
            (item_name, applicable_classes, item_type, description, level, image_URL, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts, weapon_slot)
        )

    conn.commit()


def create_item_instance(conn, user):
    cursor = conn.cursor()
    item_id = random.randint(1, approximate_item_count)
    owner_id = user + 1
    quantity = random.randint(1, 10)
    is_frozen = False
    item_origin = random.choice(origins)

    cursor.execute("SELECT type, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts FROM items WHERE item_id = %s", (item_id,))
    result = cursor.fetchone()
    if result:
        item_type, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts = result
        possible_qualities = parse_postgres_array(possible_qualities)
        possible_unusual_effects = parse_postgres_array(possible_unusual_effects)
        possible_war_paints = parse_postgres_array(possible_war_paints)
        possible_strange_parts = parse_postgres_array(possible_strange_parts)
    else:
        item_type = None
        possible_qualities = []
        possible_unusual_effects = []
        possible_war_paints = []
        possible_strange_parts = []

    
    item_quality = random.choice(possible_qualities)

    is_festivized = random.choice([False, True]) if item_type == "WEAPON" else False
    is_australium = random.choice([False, True]) if item_type == "WEAPON" and not is_festivized else False

    unusual_effect = random.choice(possible_unusual_effects) if item_type == "WEAPON" or item_type == "COSMETIC" or item_type == "TAUNT"  and random.choice([True, False]) else None
    war_paint = random.choice(possible_war_paints) if item_type == "WEAPON" and random.choice([False, True]) else None
    item_color = random.choice(colors) if item_type == "COSMETIC" and random.choice([False, True]) else None
    wear = random.choice(wears) if war_paint != None else None
    killstreak_tier = random.choice(killstreak_tiers) if item_type == "WEAPON" and random.choice([False, True]) else None
    strange_parts = [(random.choice(possible_strange_parts), random.randint(0, 1000000)) for _ in range(random.randint(1, 20))] if item_type == "WEAPON" and random.choice([False, True]) else None
    custom_name = " ".join(fake.words(random.randint(1, 5))) if random.choice([False, True]) else None
    custom_description = " ".join(fake.words(random.randint(1, 20))) if random.choice([False, True]) else None
    created_at = fake.date_this_century()
    market_value = random.randint(1, 100000)
    last_price_upadate = fake.date_between_dates(date_start=created_at, date_end=datetime.now())

    cursor.execute("""
        INSERT INTO item_instances (item_id, owner_id, quantity, item_quality, is_frozen, item_origin, 
        is_festivized, is_australium, unusual_effect, war_paint, item_color, wear, item_killstreak_tier, 
        strange_parts, custom_name, custom_description, created_at, market_value, last_price_update_at)
        VALUES (%s, %s, %s, %s::quality, %s, %s::origin, %s, %s, %s, %s, %s::color, %s::wear, %s::killstreak_tier, %s::installed_strange_part[], %s, %s, %s, %s, %s)""",
        (item_id, owner_id, quantity, item_quality, is_frozen, item_origin, 
        is_festivized, is_australium, unusual_effect, war_paint, item_color, wear, killstreak_tier, 
        strange_parts, custom_name, custom_description, created_at, market_value, last_price_upadate)
    )

    conn.commit()

def seed_item_instances(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM item_instances")
    result = cursor.fetchone()[0]
    if result > 0:
        return
    
    for user in range(count):
        for i in range(items_per_user):
            create_item_instance(conn, user)
    conn.commit()

def call_all(conn, count):
    seed_items(conn, approximate_item_count)
    seed_item_instances(conn, count)