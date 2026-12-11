import sqlite3

connection = sqlite3.connect("database.db")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_applications_company_status_date
    ON applications(company_id, status_id, application_date)
""")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_applications_status_date
    ON applications(status_id, application_date)
""")

connection.execute("""
    CREATE INDEX IF NOT EXISTS idx_applications_date
    ON applications(application_date)
""")

connection.commit()

print("Indexes on applications table:")

for row in connection.execute("PRAGMA index_list('applications')"):
    print(row)

print("\nQuery plan:")

for row in connection.execute("""
    EXPLAIN QUERY PLAN
    SELECT id, position, application_date
    FROM applications
    WHERE company_id = ?
      AND status_id = ?
      AND application_date >= ?
      AND application_date <= ?
    ORDER BY application_date DESC
""", (2, 2, "2026-01-01", "2026-12-31")):
    print(row)

connection.close()