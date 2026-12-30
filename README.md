# SuryaEbikes01

Django inventory and sales management application for an e-bike store.

## Run locally

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

Demo administrator:
- Username: `admin`
- Password: `admin123`

Use `/admin/` for category, product, color, payment mode, and sale administration.

## Code layout

- `seb01/views/dashboard.py` - dashboard tab
- `seb01/views/inventory_sales.py` - inventory and sales tab
- `seb01/views/authentication.py` - login module
