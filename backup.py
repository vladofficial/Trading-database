import os
import time
import shutil
import subprocess
import datetime
from pathlib import Path
from croniter import croniter
from dotenv import load_dotenv
from urllib.parse import urlparse

load_dotenv()

BACKUP_DIR = Path(os.getenv("BACKUP_DIR", "/app/backups"))
RETENTION = int(os.getenv("BACKUP_RETENTION_COUNT", "5"))
CRON_EXPR = os.getenv("BACKUP_INTERVAL_CRON", "0 * * * *")

db_url = os.getenv("DATABASE_URL")
if not db_url:
    raise RuntimeError("Missing DATABASE_URL in environment")

parsed_url = urlparse(db_url)
DB_USER = parsed_url.username
DB_PASS = parsed_url.password
DB_HOST = parsed_url.hostname
DB_PORT = str(parsed_url.port or 5432)
DB_NAME = parsed_url.path.lstrip("/")

BACKUP_DIR.mkdir(parents=True, exist_ok=True)

def create_backup():
    timestamp = datetime.datetime.utcnow().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"{DB_NAME}_backup_{timestamp}.sql"
    backup_path = BACKUP_DIR / backup_filename

    print(f"[+] Creating backup: {backup_path}")
    env = os.environ.copy()
    env["PGPASSWORD"] = DB_PASS

    try:
        subprocess.run([
            "pg_dump",
            "-h", DB_HOST,
            "-p", DB_PORT,
            "-U", DB_USER,
            "-F", "c",
            "-b",
            "-f", str(backup_path),
            DB_NAME
        ], check=True, env=env)
    except subprocess.CalledProcessError as e:
        print(f"[!] Backup failed with exit code {e.returncode}: {e}")
        return

    cleanup_old_backups()

def cleanup_old_backups():
    all_backups = sorted(BACKUP_DIR.glob(f"{DB_NAME}_backup_*.sql"), reverse=True)
    for old_backup in all_backups[RETENTION:]:
        print(f"[−] Removing old backup: {old_backup}")
        old_backup.unlink()

def schedule_loop():
    print(f"[~] Backup loop running with cron: {CRON_EXPR}")
    cron = croniter(CRON_EXPR, datetime.datetime.utcnow())
    next_run = cron.get_next(datetime.datetime)

    while True:
        now = datetime.datetime.utcnow()
        if now >= next_run:
            create_backup()
            next_run = cron.get_next(datetime.datetime)
        time.sleep(60)

if __name__ == "__main__":
    schedule_loop()
