import sqlite3

connection = sqlite3.connect('products.db')
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price TEXT NOT NULL,
    description TEXT NOT NULL,
    image TEXT NOT NULL
)
""")

products = [
    ("Off The Wall - Michael Jackson",
     "£17.37",
     "Vinyl, LP, Album, Stereo, Gatefold Genre: Funk/Soul",
     "OffTheWall.jpg"),

    ("USB002 - Fred again..",
     "£32.99",
     "2 x Vinyl, LP, Album. Genres: Electronic, Hip Hop. Styles: UK Garage, House, Dubstep, Techno, Breakbeat, Grime. Label: Atlantic. Released Dec 12, 2025.",
     "USB002.jpg"),

    ("Tiny Desk, 13th March 2023 - Fred again..",
     "£150.00",
     "Vinyl, LP. Limited Edition, Numbered, White. Label: The Vinyl Factory (IRL001). Country: UK. Released: Apr 2024. Genre: Electronic. Style: House, Minimal.",
     "TinyDesk.jpg")
]

cursor.executemany(
    "INSERT INTO products (name, price, description, image) VALUES (?, ?, ?, ?)",
    products
)

connection.commit()
connection.close()

print("Database created and products inserted.")