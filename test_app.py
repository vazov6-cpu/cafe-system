import os, sys, tempfile, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app import create_app


class CafeTest(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.client = create_app(os.path.join(self.dir.name, "t.db")).test_client()

    def tearDown(self):
        self.dir.cleanup()

    def order(self, table=3, qty=2):
        return self.client.post("/api/orders", json={"table": table, "items": [{"id": 1, "qty": qty}]})

    def login(self, password="admin123"):
        return self.client.post("/api/login", json={"login": "admin", "password": password})

    def test_menu(self):
        data = self.client.get("/api/menu").json
        menu = data["dishes"]
        self.assertEqual(len(menu), 20)
        self.assertTrue(all(d["composition"] and d["image"] and d["weight"] > 0 for d in menu))
        self.assertTrue({d["category"] for d in menu} <= set(data["categories"]))

    def test_old_database_is_migrated(self):
        import sqlite3
        path = os.path.join(self.dir.name, "old.db")
        con = sqlite3.connect(path)
        con.executescript("CREATE TABLE dishes (id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL,"
                          " price INTEGER NOT NULL, available INTEGER NOT NULL DEFAULT 1);"
                          "INSERT INTO dishes (name, category, price) VALUES ('Борщ український', 'Перші страви', 95);")
        con.commit(); con.close()
        data = create_app(path).test_client().get("/api/menu").json
        self.assertEqual(len(data["dishes"]), 20)
        self.assertEqual(data["dishes"][0]["calories"], 240)

    def test_order_total(self):
        res = self.order()
        self.assertEqual((res.status_code, res.json["total"]), (201, 190))

    def test_bad_table(self):
        self.assertEqual(self.order(table=99).status_code, 400)

    def test_bad_quantity(self):
        self.assertEqual(self.order(qty=0).status_code, 400)

    def test_orders_need_login(self):
        self.assertEqual(self.client.get("/api/orders").status_code, 401)

    def test_wrong_password(self):
        self.assertEqual(self.login("x").status_code, 401)

    def test_status_change(self):
        self.order()
        self.login()
        self.assertEqual(self.client.patch("/api/orders/1").json["status"], "Готується")


if __name__ == "__main__":
    unittest.main()
