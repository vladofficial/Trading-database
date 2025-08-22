import random
from enums import *
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

def convert_to_base_currency(currency, amount):
    if currency == "RUB":
        return amount
    if currency == "KEY":
        return amount * 187
    if currency == "METAL":
        return amount * (187 / (73 * 9))
    

def generate_random_item_snapshot(conn, user_count, item_id):
    cursor = conn.cursor()
    owner_id = random.randint(1, user_count)
    quantity = 1
    is_frozen = False
    item_origin = random.choice(origins)

    cursor.execute("SELECT type, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts FROM items WHERE item_id = %s", (item_id,))
    result = cursor.fetchone()
    if result:
        item_type, possible_qualities, possible_unusual_effects, possible_war_paints, possible_strange_parts = result
        possible_qualities = parse_postgres_array(possible_qualities)
        possible_unusual_effects = parse_postgres_array(possible_unusual_effects)
        possible_war_paints = parse_postgres_array(possible_war_paints)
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
    strange_parts = [[random.choice(possible_strange_parts), random.randint(0, 1000000)] for _ in range(random.randint(1, 20))] if item_type == "WEAPON" and random.choice([False, True]) else None
    custom_name = " ".join(fake.words(random.randint(1, 5))) if random.choice([False, True]) else None
    custom_description = " ".join(fake.words(random.randint(1, 20))) if random.choice([False, True]) else None
    created_at = fake.date_this_century()
    market_value = random.randint(1, 100000)
    last_price_update = fake.date_between_dates(date_start=created_at, date_end=datetime.now())

    return {
        "item_id": item_id,
        "owner_id": owner_id,
        "quantity": quantity,
        "item_quality": item_quality,
        "is_frozen": is_frozen,
        "item_origin": item_origin,
        "is_festivized": is_festivized,
        "is_australium": is_australium,
        "unusual_effect": unusual_effect,
        "war_paint": war_paint,
        "item_color": item_color,
        "wear": wear,
        "killstreak_tier": killstreak_tier,
        "strange_parts": strange_parts,
        "custom_name": custom_name,
        "custom_description": custom_description,
        "created_at": created_at.isoformat(),
        "market_value": market_value,
        "last_price_update_at": last_price_update.isoformat()
    }

def generate_random_item_properties(conn, user_count, item_id):
    quantity = 1
    cursor = conn.cursor()
    cursor.execute("SELECT type, possible_qualities, possible_unusual_effects, possible_war_paints FROM items WHERE item_id = %s", (item_id,))
    result = cursor.fetchone()
    if result:
        item_type, possible_qualities, possible_unusual_effects, possible_war_paints = result
        possible_qualities = parse_postgres_array(possible_qualities)
        possible_unusual_effects = parse_postgres_array(possible_unusual_effects)
        possible_war_paints = parse_postgres_array(possible_war_paints)
    else:
        item_type = None
        possible_qualities = []
        possible_unusual_effects = []
        possible_war_paints = []

    


    item_quality = random.choice(possible_qualities)

    is_festivized = random.choice([False, True]) if item_type == "WEAPON" else False
    is_australium = random.choice([False, True]) if item_type == "WEAPON" and not is_festivized else False

    unusual_effect = random.choice(possible_unusual_effects) if item_type == "WEAPON" or item_type == "COSMETIC" or item_type == "TAUNT"  and random.choice([True, False]) else None
    war_paint = random.choice(possible_war_paints) if item_type == "WEAPON" and random.choice([False, True]) else None
    item_color = random.choice(colors) if item_type == "COSMETIC" and random.choice([False, True]) else None
    wear = random.choice(wears) if war_paint != None else None
    killstreak_tier = random.choice(killstreak_tiers) if item_type == "WEAPON" and random.choice([False, True]) else None

    return {
        "item_id": item_id,
        "quantity": quantity,
        "item_quality": item_quality,
        "is_festivized": is_festivized,
        "is_australium": is_australium,
        "unusual_effect": unusual_effect,
        "war_paint": war_paint,
        "item_color": item_color,
        "wear": wear,
        "killstreak_tier": killstreak_tier,
    }


def parse_postgres_array(array):
    if (type(array) == list):
        return array
    array = array[1:-1]
    return array.split(",")
