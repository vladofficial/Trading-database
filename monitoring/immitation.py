import os
import random
from datetime import datetime
from faker import Faker
import psycopg2
from dotenv import load_dotenv
from pathlib import Path
from prometheus_client import start_http_server, Histogram
import time
from utility_functions import *
from enums import *
from constants import *

current_script_dir = Path(__file__).parent
env_path = current_script_dir.parent
load_dotenv(dotenv_path=env_path)

SEED_COUNT = int(os.getenv("SEED_COUNT", 10))
DB_URL = os.getenv("DATABASE_URL")


QUERY_DURATION = Histogram(
    'query_duration_seconds',
    'Duration of SQL queries in seconds',
    ['query_type']
)

conn = psycopg2.connect(DB_URL)
conn.autocommit = True
cur = conn.cursor()

user_count = SEED_COUNT
item_count = approximate_item_count
items_per_user = 5
instances_count = item_count * items_per_user
fake = Faker()

@QUERY_DURATION.labels(query_type='user_items').time()
def get_all_user_items(user_id):
    cur.execute("""
        SELECT item_instance_id FROM item_instances
        WHERE owner_id = %s
    """, (user_id,))
    return cur.fetchall()

@QUERY_DURATION.labels(query_type='item_value_calc').time()
def calculate_item_value(item_instance_id):
    cur.execute("""
        SELECT base_currency_price FROM sell_offers
        WHERE item_instance_id = %s         
    """, (item_instance_id,))
    
    result = cur.fetchone()
    if result is not None:
        cur.execute("""
            INSERT INTO price_history (
                item_id, item_properties, source,
                base_currency_price, priced_at
            ) VALUES (%s, %s, %s, %s, %s)
        """, (item_instance_id, "{}", price_sources[1], result[0], datetime.utcnow()))

@QUERY_DURATION.labels(query_type='active_auctions').time()
def get_all_active_auctions():
    cur.execute("""
        SELECT auction_id FROM auctions
        WHERE status = 'ACTIVE' AND ends_at > NOW()
        ORDER BY ends_at ASC
    """)
    return cur.fetchall()

@QUERY_DURATION.labels(query_type='create_instance').time()
def create_item_instance(user):
    cursor = conn.cursor()
    item_id = random.randint(1, approximate_item_count)
    owner_id = user + 1
    quantity = random.randint(1, 10)
    is_frozen = False
    item_origin = random.choice(origins)

    cursor.execute("""
        SELECT type, possible_qualities, possible_unusual_effects,
               possible_war_paints, possible_strange_parts
        FROM items WHERE item_id = %s
    """, (item_id,))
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

    item_quality = random.choice(possible_qualities) if possible_qualities else None
    is_festivized = random.choice([False, True]) if item_type == "WEAPON" else False
    is_australium = random.choice([False, True]) if item_type == "WEAPON" and not is_festivized else False
    unusual_effect = random.choice(possible_unusual_effects) if item_type in ["WEAPON", "COSMETIC", "TAUNT"] and random.choice([True, False]) else None
    war_paint = random.choice(possible_war_paints) if item_type == "WEAPON" and random.choice([False, True]) else None
    item_color = random.choice(colors) if item_type == "COSMETIC" and random.choice([False, True]) else None
    wear = random.choice(wears) if war_paint else None
    killstreak_tier = random.choice(killstreak_tiers) if item_type == "WEAPON" and random.choice([False, True]) else None
    strange_parts = [(random.choice(possible_strange_parts), random.randint(0, 1000000)) for _ in range(random.randint(1, 3))] if item_type == "WEAPON" and possible_strange_parts else None
    custom_name = " ".join(fake.words(random.randint(1, 5))) if random.choice([False, True]) else None
    custom_description = " ".join(fake.words(random.randint(1, 20))) if random.choice([False, True]) else None
    created_at = datetime.utcnow()
    market_value = random.randint(1, 100000)
    last_price_upadate = datetime.utcnow()

    cursor.execute("""
        INSERT INTO item_instances (
            item_id, owner_id, quantity, item_quality, is_frozen, item_origin,
            is_festivized, is_australium, unusual_effect, war_paint, item_color,
            wear, item_killstreak_tier, strange_parts, custom_name, custom_description,
            created_at, market_value, last_price_update_at
        )
        VALUES (%s, %s, %s, %s::quality, %s, %s::origin, %s, %s, %s, %s, %s::color,
                %s::wear, %s::killstreak_tier, %s::installed_strange_part[], %s, %s, %s, %s, %s)
    """, (
        item_id, owner_id, quantity, item_quality, is_frozen, item_origin,
        is_festivized, is_australium, unusual_effect, war_paint, item_color,
        wear, killstreak_tier, strange_parts, custom_name, custom_description,
        created_at, market_value, last_price_upadate
    ))
    conn.commit()

def simulate_queries():
    print("Simulating queries...")
    for user in range(user_count):
        items = get_all_user_items(user + 1)
        for item in items[:3]:
            calculate_item_value(item[0])
        create_item_instance(user)

    get_all_active_auctions()


if __name__ == "__main__":
    print("Starting Prometheus metrics server on port 8001...")
    start_http_server(8001)

    while True:
        try:
            simulate_queries()
        except Exception as e:
            print(f"Simulation error: {e}")
        time.sleep(5)
