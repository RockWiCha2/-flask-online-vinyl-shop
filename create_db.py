import sqlite3

connection = sqlite3.connect('products.db')
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    description TEXT NOT NULL,
    image TEXT NOT NULL,
    impact TEXT NOT NULL,
    artist TEXT NOT NULL,
    genre TEXT NOT NULL
)
""")

products = [
    ("A Night At The Opera - Queen",
     24.99,
     "Vinyl, LP, Album, Stereo. Classic Queen album featuring Bohemian Rhapsody.",
     "NightAtTheOpera.jpg",
     "Medium",
     "Queen",
     "Rock"),

    ("Awaken, My Love! - Childish Gambino",
     22.20,
     "Vinyl, LP, Album, Reissue. Blue 'Baby Boy' edition.",
     "AwakenMyLove.jpg",
     "Low",
     "Childish Gambino",
     "R&B"),

    ("No More Idols - Chase And Status",
     48.71,
     "2 x Vinyl, 12\" , 45 RPM. Drum and Bass classic.",
     "NoMoreIdols.jpg",
     "High",
     "Chase And Status",
     "Drum and Bass"),

    ("Live Magic - Queen",
     21.76,
     "Vinyl, LP, Album, Stereo Gatefold live album.",
     "LiveMagic.jpg",
     "Medium",
     "Queen",
     "Rock"),

    ("Random Album Title - deadmau5",
     27.17,
     "2 x Vinyl, LP, Album, Mixed, Reissue Red Translucent.",
     "RandomAlbumTitle.jpg",
     "High",
     "deadmau5",
     "Electronic"),

    ("Thriller - Michael Jackson",
     18.28,
     "Vinyl, LP, Album, Stereo Gatefold.",
     "Thriller.jpg",
     "Low",
     "Michael Jackson",
     "Pop"),

    ("Bad - Michael Jackson",
     15.49,
     "Vinyl, LP, Album, Stereo Gatefold.",
     "Bad.jpg",
     "Low",
     "Michael Jackson",
     "Pop"),

    ("The Remixes - London Grammar",
     38.73,
     "2 x Vinyl, LP, Record Store Day compilation.",
     "TheRemixes.jpg",
     "High",
     "London Grammar",
     "Indie"),

    ("USB002 - Fred again..",
     31.10,
     "2 x Vinyl, LP, Album.",
     "USB002.jpg",
     "Medium",
     "Fred again..",
     "Electronic"),

    ("Tiny Desk, 13th March 2023 - Fred again..",
     150.00,
     "Vinyl, LP. Limited Edition, Numbered, White. Label: The Vinyl Factory (IRL001). Country: UK. Released: Apr 2024. Genre: Electronic. Style: House, Minimal.",
     "TinyDesk.jpg",
     "High",
     "Fred again..",
     "Electronic"),

    ("Off The Wall - Michael Jackson",
     17.37,
     "Vinyl, LP, Album, Stereo Gatefold.",
     "OffTheWall.jpg",
     "Low",
     "Michael Jackson",
     "Pop"),

    ("Californian Soil - London Grammar",
     25.32,
     "Vinyl, LP, Album Blue Transparent edition.",
     "CalifornianSoil.jpg",
     "Medium",
     "London Grammar",
     "Indie"),

    ("Destiny - The Jacksons",
     5.18,
     "Vinyl, LP, Album Gatefold.",
     "Destiny.jpg",
     "Low",
     "The Jacksons",
     "Soul"),

    ("Actual Life (April 14 – December 17 2020) - Fred again..",
     21.78,
     "Vinyl, LP, Album, Reissue Clear edition.",
     "ActualLife1.jpg",
     "Medium",
     "Fred again..",
     "Electronic"),

    ("Actual Life 3 (January 1 - September 9 2022) - Fred again..",
     22.63,
     "Vinyl, LP, Album, Reissue Clear edition.",
     "ActualLife3.jpg",
     "Medium",
     "Fred again..",
     "Electronic"),

    ("If You Wait - London Grammar",
     25.99,
     "2 x Vinyl, LP, 45 RPM Album Gatefold.",
     "IfYouWait.jpg",
     "Medium",
     "London Grammar",
     "Indie"),

    ("Now That's What I Call Music - Various",
     20.50,
     "2 x Vinyl, LP, Compilation, Reissue.",
     "NowThatsWhatICallMusic.jpg",
     "Medium",
     "Various",
     "Compilation"),

    ("AM - Arctic Monkeys",
     23.68,
     "Vinyl, LP, Album Gatefold, 180 Gram.",
     "AM.jpg",
     "Medium",
     "Arctic Monkeys",
     "Indie Rock"),

    ("Reservoir Dogs (Original Motion Picture Soundtrack) - Various",
     16.10,
     "Vinyl, LP, Compilation, Reissue 180g.",
     "ReservoirDogs.jpg",
     "Low",
     "Various",
     "Soundtrack"),

    ("Actual Life 2 (February 2 - October 15 2021) - Fred again..",
     16.75,
     "Vinyl, LP, Album Clear edition.",
     "ActualLife2.jpg",
     "Medium",
     "Fred again..",
     "Electronic"),

    ("Back In Black - AC/DC",
     17.02,
     "Vinyl, LP, Album, Reissue, Remastered, Stereo 180 Gram.",
     "BackInBlack.jpg",
     "Medium",
     "AC/DC",
     "Rock")
]

cursor.executemany(
    "INSERT INTO products (name, price, description, image, impact, artist, genre) VALUES (?, ?, ?, ?, ?, ?, ?)",
    products
)

connection.commit()
connection.close()

print("Database created and products inserted.")