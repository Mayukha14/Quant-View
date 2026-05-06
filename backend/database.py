import sqlite3


# Connect to database
connection = sqlite3.connect("shadow_fund.db")

# Create cursor
cursor = connection.cursor()


# -----------------------------------
# CREATE TABLE
# -----------------------------------

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    ticker TEXT,

    prediction TEXT,

    confidence REAL,

    explanation TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

)
""")


# Save changes
connection.commit()

print("Database + table created successfully.")