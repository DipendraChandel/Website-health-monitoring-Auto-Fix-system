CREATE TABLE IF NOT EXISTS website_health (
	id SERIAL PRIMARY KEY,
	website_name TEXT,
	url TEXT,
	status_code INT,
	response_time_ms FLOAT,
	is_up BOOLEAN,
	checked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	status TEXT
);
