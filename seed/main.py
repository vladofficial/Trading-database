import os
import random
from datetime import datetime, timedelta
from faker import Faker
import psycopg2
from dotenv import load_dotenv
import json
from enums import *
from constants import *
import seeders.seed_V1
import seeders.seed_V2
import seeders.seed_V3
import seeders.seed_V4
import seeders.seed_V5
from utility_functions import *
import seeders
import time
from pathlib import Path

from psycopg2.extras import register_composite

load_dotenv()
SEED_COUNT = int(os.getenv("SEED_COUNT", 10))
DB_URL = os.getenv("DATABASE_URL")
current_script_dir = Path(__file__).parent
env_path = current_script_dir.parent / '.env'
load_dotenv(dotenv_path=env_path)
MIGRATION_VERSION = os.getenv("MIGRATION_VERSION")

conn = psycopg2.connect(DB_URL)

if MIGRATION_VERSION == None:
    MIGRATION_VERSION = "latest"

if MIGRATION_VERSION == "latest":
    MIGRATION_VERSION = 10000000

MIGRATION_VERSION = int(MIGRATION_VERSION)

seeder_versions = [
    (1, seeders.seed_V1.call_all),
    (2, seeders.seed_V2.call_all),
    (3, seeders.seed_V3.call_all),
    (4, seeders.seed_V4.call_all),
    (5, seeders.seed_V5.call_all),
]

for version, seeder in seeder_versions:
    if version > MIGRATION_VERSION:
        break
    seeder(conn, SEED_COUNT)

conn.commit()
conn.close()




