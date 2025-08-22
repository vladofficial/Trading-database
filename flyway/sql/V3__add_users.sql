CREATE TABLE IF NOT EXISTS users (
    user_id BIGSERIAL PRIMARY KEY,
    username TEXT,
    email TEXT,
    password_hash TEXT,
    registered_at TIMESTAMP,
    wallet_id BIGINT
);

CREATE TABLE IF NOT EXISTS wallets (
    wallet_id BIGSERIAL PRIMARY KEY,
    owner_id BIGINT,
    keys INTEGER,
    scrap_metal INTEGER,
    rubles DECIMAL,
    frozen_keys INTEGER,
    frozen_metal INTEGER,
    frozen_rubles INTEGER
);