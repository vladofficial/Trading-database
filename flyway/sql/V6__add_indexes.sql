CREATE INDEX idx_item_instances_owner_id ON item_instances(owner_id);
CREATE INDEX idx_item_instances_item_id ON item_instances(item_id);
CREATE INDEX idx_sell_offers_item_instance_id ON sell_offers(item_instance_id);
CREATE INDEX idx_auctions_active_sorted ON auctions(status, ends_at);
CREATE INDEX idx_price_history_item_id ON price_history(item_id);