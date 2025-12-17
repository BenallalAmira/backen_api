CREATE TABLE IF NOT EXISTS files (
    id SERIAL PRIMARY KEY,
    filename TEXT,
    size BIGINT,
    hash_sha256 TEXT,
    content_type TEXT,
    upload_date TIMESTAMP
);
