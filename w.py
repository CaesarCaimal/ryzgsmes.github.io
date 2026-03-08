from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Database Game (Simulasi Database)
games_db = [
    {"id": 1, "name": "Free Fire", "image": "https://upload.wikimedia.org/wikipedia/en/2/23/Free_Fire_Logo.png", "category": "Battle Royale"},
    {"id": 2, "name": "Mobile Legends", "image": "https://upload.wikimedia.org/wikipedia/en/thumb/9/9f/Mobile_Legends_Bang_Bang_logo.svg/1200px-Mobile_Legends_Bang_Bang_logo.svg.png", "category": "MOBA"},
    {"id": 3, "name": "PUBG Mobile", "image": "https://upload.wikimedia.org/wikipedia/en/5/52/PUBG_Mobile_logo.png", "category": "Battle Royale"},
    {"id": 4, "name": "Genshin Impact", "image": "https://upload.wikimedia.org/wikipedia/en/3/31/Genshin_Impact_logo.svg", "category": "RPG"},
    {"id": 5, "name": "Valorant", "image": "https://upload.wikimedia.org/wikipedia/commons/9/9f/Valorant_logo_-_color_version.svg", "category": "FPS"},
    {"id": 6, "name": "Call of Duty Mobile", "image": "https://upload.wikimedia.org/wikipedia/en/2/23/Call_of_Duty_Mobile_logo.png", "category": "FPS"},
    {"id": 7, "name": "Higgs Domino", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/6e/Higgs_Domino_Island_logo.png/640px-Higgs_Domino_Island_logo.png", "category": "Casual"},
    {"id": 8, "name": "Roblox", "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/5/53/Roblox_logo.svg/1200px-Roblox_logo.svg.png", "category": "Sandbox"},
    {"id": 9, "name": "Minecraft", "image": "https://upload.wikimedia.org/wikipedia/en/5/51/Minecraft_cover.png", "category": "Sandbox"},
    {"id": 10, "name": "Point Blank", "image": "https://upload.wikimedia.org/wikipedia/en/2/22/Point_Blank_logo.png", "category": "FPS"},
    {"id": 11, "name": "Ragnarok Origin", "image": "https://upload.wikimedia.org/wikipedia/en/2/23/Ragnarok_Origin_logo.png", "category": "MMORPG"},
    {"id": 12, "name": "One Piece Bounty Rush", "image": "https://upload.wikimedia.org/wikipedia/en/2/23/One_Piece_Bounty_Rush_logo.png", "category": "Action"},
]

# Data Produk (Simulasi)
products_db = {
    "Free Fire": [
        {"id": "ff1", "name": "140 Diamonds", "price": 20000},
        {"id": "ff2", "name": "285 Diamonds", "price": 40000},
        {"id": "ff3", "name": "710 Diamonds", "price": 100000},
        {"id": "ff4", "name": "1400 Diamonds", "price": 200000}
    ],
    "Mobile Legends": [
        {"id": "ml1", "name": "86 Diamonds", "price": 20000},
        {"id": "ml2", "name": "172 Diamonds", "price": 40000},
        {"id": "ml3", "name": "257 Diamonds", "price": 60000}
    ],
    "PUBG Mobile": [
        {"id": "pubg1", "name": "60 UC", "price": 14000},
        {"id": "pubg2", "name": "325 UC", "price": 70000}
    ]
}

@app.route('/')
def home():
    return render_template('index.html', games=games_db)

@app.route('/api/products/<game_name>')
def get_products(game_name):
    return jsonify(products_db.get(game_name, []))

@app.route('/api/order', methods=['POST'])
def process_order():
    data = request.json
    # Di sini Anda bisa menambahkan logika kirim ke Database atau API Payment Gateway
    # Untuk saat ini, kita kembalikan pesan sukses
    return jsonify({"status": "success", "message": f"Pesanan {data['game']} berhasil diproses!"})

if __name__ == '__main__':
    app.run(debug=True)