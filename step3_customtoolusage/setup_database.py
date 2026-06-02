import sqlite3

DB_PATH = "financial_advisor.db"

def setup_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            occupation TEXT,
            risk_profile TEXT,
            annual_income REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS financial_details (
            customer_id INTEGER PRIMARY KEY,
            monthly_salary REAL,
            monthly_expenses REAL,
            current_savings REAL,
            current_investments REAL,
            outstanding_loans REAL,
            number_of_dependents INTEGER,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        )
    """)

    customers = [
        (1, "Rahul Sharma", 32, "Software Engineer", "Moderate", 1800000),
        (2, "Priya Mehta", 45, "Marketing Director", "Aggressive", 3600000),
        (3, "Suresh Patel", 55, "School Teacher", "Conservative", 900000),
        (4, "Anita Desai", 38, "Freelance Designer", "Moderate", 1200000),
    ]

    financial_details = [
        (1, 150000, 85000, 450000, 320000, 800000, 1),
        (2, 300000, 120000, 1500000, 2500000, 500000, 2),
        (3, 75000, 55000, 800000, 400000, 0, 0),
        (4, 100000, 70000, 200000, 150000, 300000, 2),
    ]

    cursor.executemany(
        "INSERT OR REPLACE INTO customers VALUES (?, ?, ?, ?, ?, ?)",
        customers,
    )
    cursor.executemany(
        "INSERT OR REPLACE INTO financial_details VALUES (?, ?, ?, ?, ?, ?, ?)",
        financial_details,
    )

    conn.commit()
    conn.close()
    print(f"Database created successfully: {DB_PATH}")
    print(f"Loaded {len(customers)} sample customers (IDs 1–{len(customers)})")

if __name__ == "__main__":
    setup_database()