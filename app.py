import os, sqlite3
from functools import wraps
from flask import Flask, g, jsonify, request, render_template, session
from werkzeug.security import generate_password_hash, check_password_hash

STATUSES = ["Нове", "Готується", "Готове", "Видане"]
CATEGORIES = ["Закуски", "Перші страви", "Основні страви", "Салати", "Десерти", "Напої"]
MENU = [
    # назва, категорія, ціна, склад, ккал, зображення, вага (г/мл), позначка
    ("Борщ український", "Перші страви", 95, "Буряк, капуста, картопля, морква, томатна паста, м’ясний бульйон, сметана", 240, "borsch", 350, "Хіт"),
    ("Курячий бульйон", "Перші страви", 75, "Курча, локшина, морква, цибуля, яйце, зелень", 180, "broth", 300, ""),
    ("Крем-суп грибний", "Перші страви", 105, "Печериці, вершки, цибуля, картопля, вершкове масло, грінки", 260, "gribnyi", 300, "Новинка"),
    ("Вареники з картоплею", "Основні страви", 110, "Тісто (борошно, яйце), картопля, смажена цибуля, сметана", 420, "vareniki", 280, "Хіт"),
    ("Котлета по-київськи", "Основні страви", 165, "Куряче філе, вершкове масло, панірування, картопляне пюре", 560, "kotleta", 320, "Шеф радить"),
    ("Голубці зі сметаною", "Основні страви", 135, "Капустяне листя, фарш (свинина, яловичина), рис, томатний соус", 390, "holubtsi", 330, ""),
    ("Лосось зі спаржею", "Основні страви", 340, "Філе лосося, спаржа, лимон, оливкова олія, спеції", 430, "salmon", 280, "Шеф радить"),
    ("Паста карбонара", "Основні страви", 185, "Спагеті, бекон, жовток, пармезан, чорний перець", 610, "carbonara", 320, ""),
    ("Піца Маргарита", "Основні страви", 195, "Тісто, томатний соус, моцарела, базилік, оливкова олія", 720, "pizza", 450, "Хіт"),
    ("Бургер класичний", "Основні страви", 175, "Булочка, яловичий патті, сир чедер, салат, томат, соус", 680, "burger", 330, ""),
    ("Брускета з томатами", "Закуски", 85, "Чіабата, томати, часник, базилік, оливкова олія", 190, "bruschetta", 160, "Вегетаріанське"),
    ("Деруни зі сметаною", "Закуски", 90, "Картопля, цибуля, яйце, борошно, сметана, кріп", 340, "deruny", 220, ""),
    ("Салат грецький", "Салати", 120, "Помідори, огірки, перець, сир фета, оливки, оливкова олія", 210, "salat", 230, "Вегетаріанське"),
    ("Салат Цезар з куркою", "Салати", 145, "Курка, салат романо, пармезан, грінки, соус цезар", 330, "caesar", 250, ""),
    ("Сирники", "Десерти", 90, "Сир кисломолочний, яйце, борошно, цукор, сметана, ягоди", 380, "syrnyky", 200, "Хіт"),
    ("Тірамісу", "Десерти", 115, "Маскарпоне, савоярді, еспресо, какао, жовтки, цукор", 450, "tiramisu", 150, "Новинка"),
    ("Узвар", "Напої", 35, "Сухофрукти (яблуко, груша, слива), вода, мед", 90, "uzvar", 250, ""),
    ("Кава американо", "Напої", 45, "Еспресо, гаряча вода", 5, "coffee", 200, ""),
    ("Капучино", "Напої", 60, "Еспресо, молоко, молочна піна", 120, "cappuccino", 250, ""),
    ("Лимонад домашній", "Напої", 55, "Лимон, м’ята, вода, цукор, лід", 110, "lemonade", 400, "Вегетаріанське"),
]


def create_app(db_path="cafe.db"):
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-only-key")
    app.config["DB"] = db_path

    def db():
        if "db" not in g:
            g.db = sqlite3.connect(app.config["DB"])
            g.db.row_factory = sqlite3.Row
            g.db.execute("PRAGMA foreign_keys = ON")
        return g.db

    @app.teardown_appcontext
    def close(_):
        if "db" in g:
            g.db.close()

    def rows(sql, *args):
        return [dict(r) for r in db().execute(sql, args)]

    def error(text, code=400):
        return jsonify(error=text), code

    def staff_only(view):
        @wraps(view)
        def wrapper(*a, **kw):
            if not session.get("staff"):
                return error("Потрібна авторизація", 401)
            return view(*a, **kw)
        return wrapper

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/staff")
    def staff():
        return render_template("staff.html")

    @app.get("/api/menu")
    def menu():
        return jsonify(dict(categories=CATEGORIES, dishes=rows("SELECT * FROM dishes WHERE available = 1 ORDER BY id")))

    @app.post("/api/orders")
    def create_order():
        data = request.get_json(silent=True) or {}
        table, items = data.get("table"), data.get("items")
        if type(table) is not int or not 1 <= table <= 20:
            return error("Номер столика має бути від 1 до 20")
        if not isinstance(items, list) or not items:
            return error("Кошик порожній")
        lines = []
        for item in items:
            if not isinstance(item, dict) or type(item.get("qty")) is not int or not 1 <= item["qty"] <= 50:
                return error("Некоректна кількість")
            dish = db().execute("SELECT * FROM dishes WHERE id = ? AND available = 1",
                                (item.get("id"),)).fetchone()
            if dish is None:
                return error("Страва недоступна")
            lines.append((dish["id"], item["qty"], dish["price"]))
        total = sum(q * p for _, q, p in lines)
        with db() as con:
            order_id = con.execute("INSERT INTO orders (table_no, total) VALUES (?, ?)",
                                   (table, total)).lastrowid
            con.executemany("INSERT INTO order_items VALUES (?, ?, ?, ?)",
                            [(order_id, *line) for line in lines])
        return jsonify(id=order_id, total=total), 201

    @app.post("/api/login")
    def login():
        data = request.get_json(silent=True) or {}
        user = db().execute("SELECT * FROM users WHERE login = ?", (str(data.get("login")),)).fetchone()
        if user is None or not check_password_hash(user["password"], str(data.get("password"))):
            return error("Невірний логін або пароль", 401)
        session["staff"] = user["login"]
        return jsonify(ok=True)

    @app.get("/api/orders")
    @staff_only
    def orders():
        result = rows("SELECT * FROM orders ORDER BY id DESC")
        for order in result:
            order["items"] = rows("SELECT d.name, i.qty FROM order_items i JOIN dishes d "
                                  "ON d.id = i.dish_id WHERE i.order_id = ?", order["id"])
        return jsonify(result)

    @app.patch("/api/orders/<int:order_id>")
    @staff_only
    def next_status(order_id):
        order = db().execute("SELECT status FROM orders WHERE id = ?", (order_id,)).fetchone()
        if order is None:
            return error("Замовлення не знайдено", 404)
        pos = STATUSES.index(order["status"])
        status = STATUSES[min(pos + 1, len(STATUSES) - 1)]
        with db() as con:
            con.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
        return jsonify(status=status)

    @app.get("/api/stats")
    @staff_only
    def stats():
        return jsonify(rows("SELECT d.name, SUM(i.qty) AS qty, SUM(i.qty * i.price) AS revenue "
                            "FROM order_items i JOIN dishes d ON d.id = i.dish_id "
                            "GROUP BY d.id ORDER BY revenue DESC"))

    with app.app_context():
        with db() as con:
            con.executescript(open(os.path.join(app.root_path, "schema.sql"), encoding="utf-8").read())
            # міграція старої бази: нові колонки та нові страви меню
            have = {c["name"] for c in con.execute("PRAGMA table_info(dishes)")}
            for col, ddl in (("composition", "TEXT NOT NULL DEFAULT ''"),
                             ("calories", "INTEGER NOT NULL DEFAULT 0"),
                             ("image", "TEXT NOT NULL DEFAULT ''"),
                             ("weight", "INTEGER NOT NULL DEFAULT 0"),
                             ("badge", "TEXT NOT NULL DEFAULT ''")):
                if col not in have:
                    con.execute(f"ALTER TABLE dishes ADD COLUMN {col} {ddl}")
            for name, cat, price, comp, kcal, img, weight, badge in MENU:
                if con.execute("SELECT 1 FROM dishes WHERE name = ?", (name,)).fetchone():
                    con.execute("UPDATE dishes SET composition = ?, calories = ?, image = ?, weight = ?, badge = ? "
                                "WHERE name = ?", (comp, kcal, img, weight, badge, name))
                else:
                    con.execute("INSERT INTO dishes (name, category, price, composition, calories, image, weight, badge) "
                                "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", (name, cat, price, comp, kcal, img, weight, badge))
            con.execute("INSERT OR IGNORE INTO users VALUES (?, ?)",
                        ("admin", generate_password_hash(os.environ.get("ADMIN_PASSWORD", "admin123"))))
    return app


if __name__ == "__main__":
    create_app().run(port=5000)
