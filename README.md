# Django form with JavaScript

A course exercise: a menu item form that JavaScript sends with `fetch`, so the page does not reload. Django
validates it, saves it and answers with JSON. If something is missing, the answer lists the errors and the page
shows them.

- [myapp/templates/menu_items.html](myapp/templates/menu_items.html): the form and the JavaScript
- [myapp/views.py](myapp/views.py): validation, saving and the JSON answer

## Run it

You need Python 3.12.

```bash
git clone https://github.com/yousefmfawzy/form-with-JavaScript.git
cd form-with-JavaScript
python -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and submit the form. It uses SQLite by default. For MySQL, install `mysqlclient` and set `DB_NAME`, `DB_USER` and
`DB_PASSWORD`.

## Tests

```bash
python manage.py test
```

They cover a valid form and a form with a missing value.
