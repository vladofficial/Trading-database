CREATE TYPE killstreak_tier AS ENUM(
    'NONE',
    'KILLSTREAK',
    'SPECIALIZED',
    'PROFESSIONAL'
);

CREATE TYPE wear AS ENUM(
    'FACTORY_NEW',
    'MINIMAL_WEAR',
    'FIELD_TESTED',
    'WELL_WORN',
    'BATTLE_SCARRED'
);


CREATE TYPE origin AS ENUM(
    'DROP',
    'CRAFT',
    'GIFT',
    'PURCHASE',
    'TRADE',
    'UNBOX',
    'PROMO',
    'OTHER'
);

CREATE TYPE class AS ENUM(
    'SCOUT',
    'SOLDIER',
    'PYRO',
    'DEMOMAN',
    'HEAVY',
    'ENGINEER',
    'MEDIC',
    'SNIPER',
    'SPY'
);

CREATE TYPE weapon_slot AS ENUM(
    'PRIMARY',
    'SECONDARY',
    'MELEE'
);

CREATE TYPE item_type AS ENUM(
    'WEAPON',
    'COSMETIC',
    'ACTION',
    'CRAFT',
    'TOOL',
    'TAUNT'
);

CREATE TYPE quality AS ENUM(
    'NORMAL',
    'UNIQUE',
    'VINTAGE',
    'GENUINE',
    'STRANGE',
    'UNUSUAL',
    'HAUNTED',
    'COLLECTORS',
    'DECORATED',
    'COMMUNITY',
    'SELFMADE',
    'VALVE'
);

CREATE TYPE offer_type AS ENUM (
    'BUY',
    'SELL'
);

CREATE TYPE offer_end_status AS ENUM (
    'COMPLETED',
    'CANCELLED'
);

CREATE TYPE auction_status AS ENUM (
    'ACTIVE',
    'COMPLETED',
    'CANCELLED'
);

CREATE TYPE auction_end_status AS ENUM (
    'BOUGHT',
    'EXPIRED'
);


CREATE TYPE currency AS ENUM (
    'RUB',
    'METAL',
    'KEY'
);

CREATE TYPE transaction_type AS ENUM (
    'ITEM_TRANSFER',
    'MONEY_TRANSFER',
    'AUCTION_PAYMENT',
    'OFFER_SALE',
    'PROMOTION_PAYMENT'
);

CREATE TYPE price_source AS ENUM (
    'AUCTION',
    'OFFER'
);

CREATE TYPE color AS ENUM (
    'A_COLOR_SIMILAR_TO_SLATE',
    'A_DEEP_COMMITMENT_TO_PURPLE',
    'A_DISTINCTIVE_LACK_OF_HUE',
    'A_MANNS_MINT',
    'AFTER_EIGHT',
    'AGED_MOUSTACHE_GREY',
    'AN_EXTRAORDINARY_ABUNDANCE_OF_TINGE',
    'AUSTRALIUM_GOLD',
    'DARK_SALMON_INJUSTICE',
    'DRABLY_OLIVE',
    'INDUBITABLY_GREEN',
    'MUSKELMANNBRAUN',
    'NOBLE_HATTERS_VIOLET',
    'PECULIARLY_DRAB_TINCTURE',
    'PINK_AS_HELL',
    'RADIGAN_CONAGHER_BROWN',
    'THE_BITTER_TASTE_OF_DEFEAT_AND_LIME',
    'THE_COLOR_OF_A_GENTLEMANNS_BUSINESS_PANTS',
    'YE_OLDE_RUSTIC_COLOUR',
    'ZEPHENIAHS_GREED',
    'AN_AIR_OF_DEBONAIR',
    'OPERATORS_OVERALLS',
    'TEAM_SPIRIT',
    'THE_VALUE_OF_TEAMWORK',
    'CREAM_SPIRIT',
    'WATERLOGGED_LAB_COAT'
);

CREATE TYPE installed_strange_part AS (
    part_id BIGINT,
    kills INTEGER
);

CREATE TABLE IF NOT EXISTS unusual_effects (
    effect_id BIGSERIAL PRIMARY KEY,
    effect_name TEXT,
    gif_URL TEXT
);

CREATE TABLE IF NOT EXISTS war_paints (
    war_paint_id BIGSERIAL PRIMARY KEY,
    war_paint_name TEXT,
    image_URL TEXT
);

CREATE TABLE IF NOT EXISTS strange_parts (
    part_id BIGSERIAL PRIMARY KEY,
    part_name TEXT,
    part_description TEXT,
    icon_URL TEXT
);