CREATE TABLE IF NOT EXISTS sell_offers (
    offer_id BIGSERIAL PRIMARY KEY,
    item_instance_id BIGINT,
    creator_id BIGINT,
    price DECIMAL,
    currency_type currency,
    base_currency_price DECIMAL,
    created_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS buy_offers (
    offer_id BIGSERIAL PRIMARY KEY,
    item_id BIGINT,
    item_properties JSON,
    creator_id BIGINT,
    price DECIMAL,
    currency_type currency,
    base_currency_price DECIMAL,
    created_at TIMESTAMP 
);

CREATE TABLE IF NOT EXISTS auctions (
    auction_id BIGSERIAL PRIMARY KEY,
    item_instance_id BIGINT,    
    owner_id BIGINT,
    currency_type currency,
    start_price DECIMAL,
    base_currency_start_price DECIMAL,
    min_step DECIMAL,
    started_at TIMESTAMP,
    ends_at TIMESTAMP,
    is_promoted BOOLEAN,
    status auction_status,
    current_highest_bid_id BIGINT
);

CREATE TABLE IF NOT EXISTS auction_bids (
    auction_bid_id BIGSERIAL PRIMARY KEY,
    auction_id BIGINT,
    bidder_id BIGINT,
    currency_type currency,
    amount DECIMAL,
    base_currency_price DECIMAL,
    placed_at TIMESTAMP,
    is_frozen BOOLEAN
);