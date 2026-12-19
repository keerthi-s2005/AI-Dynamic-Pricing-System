# AI-Driven Dynamic Pricing System for E-Commerce

A full-stack Python Flask and machine learning e-commerce platform (**ProStore India**) combining a multi-category storefront, interactive transport and movie seat booking, dynamic price adjustments powered by a scikit-learn `RandomForestRegressor`, and an admin pricing insights dashboard.

---

## Overview & Problem Addressed

Static e-commerce catalogues cannot automatically react to shifting inventory, demand spikes, competitor pricing, or seasonal surges. This project addresses that limitation by integrating a trained regression model (`model.pkl`) alongside Flask, SQLite, and Chart.js so product prices dynamically respond to simulated market signals while administrators retain seasonal override controls and inventory visibility.

## Verified Features

- **Multi-Category Storefront:** Browse Fashion, Gadgets, Grocery, Stationary, Transport, and Entertainment listings with search, sorting, wishlist, notifications, and light/dark themes.
- **ML-Assisted Dynamic Pricing:** `/products` loads a `RandomForestRegressor` pipeline (`model.pkl`) to compute price adjustments constrained relative to base prices.
- **QuickView & Price History:** Product detail modals display 7-day Chart.js price trend lines, star ratings, and customer reviews.
- **Interactive Seat Selection:** Dedicated reservation UI for flights, sleeper buses, and cinema tickets featuring `Standard`, `Premium`, and `Business` tiers.
- **Cart & Promotional Coupons:** Slide-over cart drawer supporting item selection, quantity updates, and promotional discounts (`SAVE10`, `FESTIVE20`).
- **Admin Analytics Dashboard (`/admin`):** Rainy Season and Festive Season pricing mode toggles, category doughnut and 7-day revenue Chart.js visualizations, and product inventory CRUD.

## Screenshots

| Storefront Catalogue | QuickView & AI Price History | Admin AI Insights Dashboard |
| :---: | :---: | :---: |
| ![Storefront Catalogue](docs/screenshots/01-homepage-catalogue.webp) | ![QuickView AI Price History](docs/screenshots/02-dynamic-pricing-quickview.webp) | ![Admin AI Dashboard](docs/screenshots/05-admin-ai-dashboard.webp) |

## Technology Stack

- **Backend:** Python 3, Flask, Flask-Session, Werkzeug
- **Machine Learning:** scikit-learn (`RandomForestRegressor`), pandas, numpy, pickle
- **Database:** SQLite (`database.db`, auto-initialized on startup)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Chart.js (CDN)

## Folder Structure

```text
AI-Dynamic-Pricing-System/
├── app.py                  # Flask server, SQLite initialization, ML pricing & admin routes
├── train_model.py          # Synthetic dataset generator and RandomForestRegressor trainer
├── model.pkl               # Pre-trained RandomForestRegressor artifact
├── requirements.txt        # Python dependencies
├── .env.example            # Safe environment configuration template
├── static/assets/          # Categorized product and booking images
├── templates/
│   ├── index.html          # Customer storefront and interactive modals
│   ├── admin.html          # Seller AI insights and inventory CRUD portal
│   └── login.html          # Authentication UI
└── docs/screenshots/       # Portfolio & documentation WebP previews
```

## Setup & Installation

### Prerequisites
- Python 3.10+ (tested on Python 3.14 with scikit-learn 1.9.0)

### 1. Create Virtual Environment & Install Dependencies
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` and set a local session secret:
```bash
cp .env.example .env
```
```env
SECRET_KEY=replace-with-a-long-random-secret
```

### 3. Train or Refresh the ML Model (Optional / Version Compatibility)
If your local `scikit-learn` version differs from the serialized `model.pkl`, retrain the model reproducibly:
```bash
python train_model.py
```

### 4. Run the Application
```bash
python app.py
```
Open `http://127.0.0.1:5000` in your browser. SQLite (`database.db`) initializes automatically on first launch with sample products.

## Known Limitations
- Storefront product grids augment seeded database items with client-side catalogue generators and `localStorage` cart/wishlist state.
- Demo admin credentials in `templates/login.html` are intended strictly for local demonstration and should be replaced before public deployment.
