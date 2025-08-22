CREATE TABLE IF NOT EXISTS items (
    item_id BIGSERIAL PRIMARY KEY,
    name TEXT,
    applicable_classes class[],
    type item_type,
    description TEXT,
    level INTEGER,
    image_URL TEXT,
    possible_qualities quality[],
    possible_unusual_effects BIGINT[],
    possible_war_paints BIGINT[],
    possible_strange_parts BIGINT[],
    item_weapon_slot weapon_slot
);

CREATE TABLE IF NOT EXISTS item_instances (
    item_instance_id BIGSERIAL PRIMARY KEY,
    item_id BIGINT,
    owner_id BIGINT,
    quantity INTEGER,
    item_quality quality,   
    is_frozen BOOLEAN,
    item_origin origin,
    is_festivized BOOLEAN,
    is_australium BOOLEAN,
    unusual_effect BIGINT,
    war_paint BIGINT,
    item_color color,
    wear wear,
    item_killstreak_tier killstreak_tier,
    strange_parts installed_strange_part[],
    custom_name TEXT,
    custom_description TEXT,
    created_at TIMESTAMP,   
    market_value DECIMAL, 
    last_price_update_at TIMESTAMP
);