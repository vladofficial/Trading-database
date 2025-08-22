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




def seed_offer_history(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM offer_history")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    offer_count = count * 2
    for _ in range(offer_count):
        offer_id = random.randint(1, 10000) 
        offer_type = random.choice(offer_types)
        completed_at = fake.date_time_between(start_date="-1d", end_date="now")
        item_snapshot = generate_random_item_snapshot(conn, count, random.randint(1, approximate_item_count))
        price = round(random.uniform(10, 500), 2)
        currency = random.choice(currencies)
        buyer_id = random.randint(1, count)
        seller_id = random.randint(1, count)
        while buyer_id == seller_id:
            seller_id = random.randint(1, count)
        end_status = random.choice(offer_end_statuses)

        cursor.execute("""
            INSERT INTO offer_history (offer_id, type, completed_at, item_snapshot, price, currency_type, buyer_id, seller_id, end_status)
            VALUES (%s, %s, %s, %s::json, %s, %s, %s, %s, %s)
        """, (
            offer_id, offer_type, completed_at, json.dumps(item_snapshot), price, currency, buyer_id, seller_id, end_status
        ))

    conn.commit()

def seed_auction_history(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM auction_history")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    auction_count = count
    for _ in range(auction_count):
        auction_id = random.randint(1, 10000) 
        winner_id = random.randint(1, count)
        owner_id = random.randint(1, count)
        while winner_id == owner_id:
            winner_id = random.randint(1, count)
        final_price = round(random.uniform(10, 500), 2)
        currency = random.choice(currencies)
        base_currency_price = convert_to_base_currency(currency, final_price)
        item_snapshot = generate_random_item_snapshot(conn, count, random.randint(1, approximate_item_count))
        completed_at = fake.date_time_between(start_date="-1d", end_date="now")
        end_status = random.choice(auction_end_statuses)

        cursor.execute("""
            INSERT INTO auction_history (auction_id, winner_id, owner_id, final_price, currency_type, base_currency_price, item_snapshot, completed_at, end_status)
            VALUES (%s, %s, %s, %s, %s, %s, %s::json, %s, %s)
        """, (
            auction_id, winner_id, owner_id, final_price, currency, base_currency_price, json.dumps(item_snapshot), completed_at, end_status
        ))

    conn.commit()


def seed_transactions(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM transactions")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    transaction_count = count * 5

    for _ in range(transaction_count):
        from_user_id = random.randint(1, count)
        to_user_id = random.randint(1, count)
        while from_user_id == to_user_id:
            to_user_id = random.randint(1, count)
        item_snapshot = generate_random_item_snapshot(conn, count, random.randint(1, approximate_item_count))
        auction_id = random.choice([None, random.randint(1, 10000)])
        offer_id = random.choice([None, random.randint(1, 10000)])
        amount = round(random.uniform(10, 500), 2)
        currency = random.choice(currencies)
        transaction_type = random.choice(transaction_types)
        done_at = fake.date_time_this_year()

        cursor.execute("""
            INSERT INTO transactions (from_user_id, to_user_id, item_snapshot, auction_id, offer_id, amount, currency_type, type, done_at)
            VALUES (%s, %s, %s::json, %s, %s, %s, %s, %s, %s)
        """, (
            from_user_id, to_user_id, json.dumps(item_snapshot), auction_id, offer_id, amount, currency, transaction_type, done_at
        ))

    conn.commit()


def seed_price_history(conn, count):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM price_history")
    result = cursor.fetchone()[0]
    if result > 0:
        return    
    
    price_history_count = 1000
    for _ in range(price_history_count):
        item_id = random.randint(1, approximate_item_count)
        item_properties = generate_random_item_properties(conn, count, item_id)
        price_source = random.choice(price_sources)
        base_currency_price = round(random.uniform(10, 500), 2)
        priced_at = fake.date_time_this_century()

        cursor.execute("""
            INSERT INTO price_history (item_id, item_properties, source, base_currency_price, priced_at)
            VALUES (%s, %s::json, %s, %s, %s)
        """, (
            item_id, json.dumps(item_properties), price_source, base_currency_price, priced_at
        ))

    conn.commit()

def seed_inventory_value_snapshot(conn, count):
    fake = Faker()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM inventory_value_snapshots")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    snapshot_count = count
    for user_id in range(snapshot_count):
        total_value = round(random.uniform(100, 100000), 2)
        calculated_at = fake.date_time_this_century()

        cursor.execute("""
            INSERT INTO inventory_value_snapshots (user_id, total_value, calculated_at)
            VALUES (%s, %s, %s)
        """, (
            user_id, total_value, calculated_at
        ))

    conn.commit()

def call_all(conn, count):
    seed_transactions(conn, count)
    seed_price_history(conn, count)
    seed_inventory_value_snapshot(conn, count)