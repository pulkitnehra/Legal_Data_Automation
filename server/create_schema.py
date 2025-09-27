# Moved from root create_schema.py
import sqlite3

DB_PATH = "trademark_disputes.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS trademark_disputes (
	docket_no TEXT PRIMARY KEY,
	date_filed TEXT,
	district_court TEXT,
	plaintiff TEXT,
	defendant TEXT,
	patent_or_trademark_no TEXT,
	date_of_patent_or_trademark TEXT,
	holder_of_patent_or_trademark TEXT,
	date_included TEXT,
	included_by TEXT,
	decision_judgement TEXT,
	clerk TEXT,
	deputy_clerk TEXT,
	date TEXT
);
"""

def create_schema():
	conn = sqlite3.connect(DB_PATH)
	cursor = conn.cursor()
	cursor.executescript(SCHEMA)
	conn.commit()
	conn.close()

if __name__ == "__main__":
	create_schema()
	print("Database schema created.")
# Database schema creation
# ...existing code will be moved here...
