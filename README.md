# AI Dynamic Pricing E-Commerce System

A Flask-based e-commerce demo that estimates dynamic product prices using a
Random Forest regression model. The application includes product browsing,
cart and checkout endpoints, an admin page, and sales statistics.

## Features

- Product catalogue with category-based static assets
- Dynamic price prediction using product price, demand, stock, cart activity,
  competitor price, and hour of day
- Cart and checkout endpoints
- Admin page and sales statistics endpoint
- SQLite database initialized automatically on first run
- Model training script using generated sample data

## Tech stack

- Python and Flask
- SQLite
- NumPy, pandas, scikit-learn
- Random Forest Regressor

## Setup (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. Set a local session secret for this terminal:

   ```powershell
   $env:SECRET_KEY = "replace-this-with-a-long-random-value"
   ```

6. Start the application:

   ```powershell
   python app.py
   ```

7. Open `http://127.0.0.1:5000`.

The SQLite database (`database.db`) is created automatically when the app starts.
It is intentionally excluded from this repository so each clone starts with a
fresh local database.

## Train the model (optional)

The repository includes `model.pkl`. To regenerate it:

```powershell
python train_model.py
```

## Demo admin account

The current application code creates a demo admin account on first startup:
- Email: `admin@prostore.in`
- Password: `admin123`

This is for local demonstration only. Do not deploy this account or password
to a public production service. Change the initialization logic and use a
secure, individually configured administrator credential before deployment.

## Security notes

- `SECRET_KEY` should be a unique, random value and must not be committed.
- The included admin credential is a demo credential and must be changed before
  any public deployment.
- This project is a demonstration, not a production-ready payment or commerce
  system. Review authentication, authorization, input validation, stock
  handling, and CSRF protections before deployment.
