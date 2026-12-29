# Автоматизована система закладу харчування
pip install -r requirements.txt
python app.py      # http://127.0.0.1:5000 (меню), /staff (персонал: admin / admin123)
python -m unittest discover tests
Перед публікацією задайте змінні середовища SECRET_KEY та ADMIN_PASSWORD.
