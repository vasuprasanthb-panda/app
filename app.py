from flask import Flask, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>SASI Café</title>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css">
    <style>
        body {
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(135deg, #fff8f0, #ffe8d6);
            margin: 0;
            padding: 0;
            text-align: center;
        }
        header {
            background: linear-gradient(90deg, #a0522d, #d2691e);
            color: white;
            padding: 25px;
            font-size: 2.2em;
            font-weight: bold;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
            border-bottom-left-radius: 20px;
            border-bottom-right-radius: 20px;
        }
        .menu {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            margin: 40px auto;
            gap: 20px;
            max-width: 900px;
        }
        .item {
            background: white;
            border-radius: 15px;
            padding: 20px;
            width: 220px;
            box-shadow: 0 8px 16px rgba(0,0,0,0.15);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
        }
        .item:hover {
            transform: scale(1.05);
            box-shadow: 0 12px 24px rgba(0,0,0,0.25);
        }
        .item i {
            font-size: 40px;
            color: #d2691e;
            margin-bottom: 10px;
        }
        h3 {
            margin: 10px 0 5px;
            font-weight: 600;
        }
        p {
            margin: 0;
            color: #333;
        }
        footer {
            margin-top: 30px;
            padding: 15px;
            font-size: 0.9em;
            color: #444;
        }
    </style>
</head>
<body>
    <header>☕ Welcome to SASI Café ☕</header>
    <div class="menu">
        <div class="item">
            <i class="fas fa-mug-hot"></i>
            <h3>Espresso</h3>
            <p>Strong & bold - ₹120</p>
        </div>
        <div class="item">
            <i class="fas fa-coffee"></i>
            <h3>Cappuccino</h3>
            <p>Perfectly balanced - ₹150</p>
        </div>
        <div class="item">
            <i class="fas fa-glass-whiskey"></i>
            <h3>Cold Coffee</h3>
            <p>Refreshing & chilled - ₹180</p>
        </div>
        <div class="item">
            <i class="fas fa-cookie-bite"></i>
            <h3>Chocolate Brownie</h3>
            <p>Sweet & gooey - ₹100</p>
        </div>
    </div>
    <footer>
        <p>📍 SASI Café - Open 8AM to 10PM | Contact: +91-9876543210</p>
    </footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_TEMPLATE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
