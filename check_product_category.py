import sqlite3

db_path = 'products.db'
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Check all products with their categories and images
cursor.execute("SELECT id, name, category, image FROM products WHERE deleted_at IS NULL")
products = cursor.fetchall()

print("Products with categories and images:")
for p in products:
    print(f"ID: {p[0]}, Name: {p[1]}, Category: {p[2]}, Image: {p[3]}")

conn.close()
