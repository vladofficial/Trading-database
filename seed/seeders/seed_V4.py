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



def seed_sell_offers(conn, count):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM sell_offers")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    offer_count = max(count // 5, 1)

    for i in range(offer_count):
        item_instance_id = random.randint(1, count * items_per_user)
        cursor.execute("SELECT owner_id, created_at FROM item_instances WHERE item_instance_id = %s", (item_instance_id,))
        result = cursor.fetchone()
        if result:
            owner_id, created_at = result
        else:
            owner_id = 1
            created_at = fake.date_this_century()

        creator_id = owner_id
        price = random.randint(1, 100000)
        currency_type = random.choice(currencies)
        base_currency_price = convert_to_base_currency(currency_type, price)

        offer_created_at = fake.date_between_dates(date_start=created_at, date_end=datetime.now())

        cursor.execute("""
            INSERT INTO sell_offers (item_instance_id, creator_id, price, currency_type, base_currency_price, created_at)
            VALUES (%s, %s, %s, %s, %s, %s)""",
            (item_instance_id, creator_id, price, currency_type, base_currency_price, offer_created_at)
        )

    conn.commit()

def seed_buy_offers(conn, count):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM buy_offers")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    offer_count = max(count // 5, 1)

    for i in range(offer_count):
        
        item_properties = generate_random_item_properties(conn, count, random.randint(1, approximate_item_count))
        creator_id = random.randint(1, count)
        price = random.randint(1, 100000)
        currency_type = random.choice(currencies)
        base_currency_price = convert_to_base_currency(currency_type, price)

        offer_created_at = fake.date_this_century()

        cursor.execute("INSERT INTO buy_offers (item_id, item_properties, creator_id, price, currency_type, base_currency_price, created_at) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                       (item_properties["item_id"], json.dumps(item_properties), creator_id, price, currency_type, base_currency_price, offer_created_at))
    
    conn.commit()

def seed_auctions_and_bids(conn, count):
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM auctions")
    result = cursor.fetchone()[0]
    if result > 0:
        return
    
    cursor.execute("SELECT COUNT(*) FROM auction_bids")
    result = cursor.fetchone()[0]
    if result > 0:
        return

    auction_count = max(1, count // 5)
    used_items = set()

    for auction_id in range(1, auction_count + 1):
        while True:
            item_instance_id = random.randint(1, approximate_item_count)
            if item_instance_id not in used_items:
                used_items.add(item_instance_id)
                break

        owner_id = random.randint(1, count)
        currency = random.choice(currencies)
        start_price = round(random.uniform(10, 100), 2)
        base_currency_price = convert_to_base_currency(currency, start_price)

        min_step = round(random.uniform(1, 10), 2)

        started_at = fake.date_time_between(start_date="-5d", end_date="-1d")
        ends_at = started_at + timedelta(days=random.randint(1, 7))
        is_promoted = random.choice([True, False])
        status = random.choice(auction_statuses)

        cursor.execute("""
            INSERT INTO auctions (
                item_instance_id, owner_id, currency_type,
                start_price, base_currency_start_price,
                min_step, started_at, ends_at,
                is_promoted, status, current_highest_bid_id
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NULL)
            RETURNING auction_id
        """, (
            item_instance_id, owner_id, currency,
            start_price, base_currency_price,
            min_step, started_at, ends_at,
            is_promoted, status
        ))

        result = cursor.fetchone()
        if result:    
            inserted_auction_id = result[0]
        else:
            inserted_auction_id = 1
    

        bidder_id = random.randint(1, count)
        while bidder_id == owner_id:
            bidder_id = random.randint(1, count)

        bid_amount = round(start_price + min_step + random.uniform(0.01, 10), 2)
        bid_base_price = convert_to_base_currency(currency, bid_amount)
        placed_at = fake.date_time_between(start_date=started_at, end_date=ends_at)

        cursor.execute("""
            INSERT INTO auction_bids (
                auction_id, bidder_id, currency_type,   
                amount, base_currency_price, placed_at, is_frozen
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
            RETURNING auction_bid_id
        """, (
            inserted_auction_id, bidder_id, currency,
            bid_amount, bid_base_price, placed_at, random.choice([True, False])
        ))

        result = cursor.fetchone()
        if result:
            bid_id = result[0]
        else:
            bid_id = 1

        cursor.execute("""
            UPDATE auctions SET current_highest_bid_id = %s
            WHERE auction_id = %s
        """, (bid_id, inserted_auction_id))
    conn.commit()

def call_all(conn, count):
    seed_sell_offers(conn, count)
    seed_buy_offers(conn, count)
    seed_auctions_and_bids(conn, count)