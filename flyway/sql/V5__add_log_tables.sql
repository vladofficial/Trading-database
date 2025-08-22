CREATE TABLE IF NOT EXISTS offer_history (
    offer_history_id BIGSERIAL PRIMARY KEY,
    offer_id BIGINT,
    type offer_type,
    completed_at TIMESTAMP,
    item_snapshot JSON, 
    price DECIMAL,
    currency_type currency,
    buyer_id BIGINT,
    seller_id BIGINT,
    end_status offer_end_status  
);

CREATE TABLE IF NOT EXISTS auction_history (
    auction_history_id BIGSERIAL PRIMARY KEY,
    auction_id BIGINT,
    winner_id BIGINT,
    owner_id BIGINT,
    final_price DECIMAL,
    currency_type currency,
    base_currency_price DECIMAL,
    item_snapshot JSON,
    completed_at TIMESTAMP,
    end_status auction_end_status
);

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id BIGSERIAL PRIMARY KEY,
    from_user_id BIGINT,
    to_user_id BIGINT,
    item_snapshot JSON,
    auction_id BIGINT,
    offer_id BIGINT,
    amount DECIMAL,
    currency_type currency,
    type transaction_type,
    done_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS price_history (
    price_history_id BIGSERIAL PRIMARY KEY,
    item_id BIGINT,
    item_properties JSON,
    source price_source,
    base_currency_price DECIMAL,
    priced_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS inventory_value_snapshots (
    inventory_value_snapshot_id BIGSERIAL PRIMARY KEY,
    user_id BIGINT,
    total_value DECIMAL,
    calculated_at TIMESTAMP  
);