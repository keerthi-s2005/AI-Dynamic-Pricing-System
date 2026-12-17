import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
import pickle

def generate_synthetic_data():
    np.random.seed(42)
    n_rows = 2000

    # Features
    base_price = np.random.uniform(500, 50000, n_rows)
    demand_score = np.random.uniform(0, 100, n_rows)
    stock = np.random.randint(0, 100, n_rows)
    cart_additions = np.random.randint(0, 50, n_rows)
    competitor_price = base_price * np.random.uniform(0.9, 1.1, n_rows)
    hour_of_day = np.random.randint(0, 24, n_rows)

    # Target Logic
    price_mod = (1 + (demand_score/500) + (cart_additions/200) - (stock/1000))

    # ✅ FIXED VECTOR CONDITION (proper indentation)
    time_mod = np.where(
        (hour_of_day >= 18) & (hour_of_day <= 22),
        1.05,
        1.0
    )

    optimized_price = competitor_price * price_mod * time_mod

    df = pd.DataFrame({
        'base_price': base_price,
        'demand_score': demand_score,
        'stock': stock,
        'cart_additions': cart_additions,
        'competitor_price': competitor_price,
        'hour_of_day': hour_of_day,
        'optimized_price': optimized_price
    })

    return df

def train():
    df = generate_synthetic_data()
    X = df.drop('optimized_price', axis=1)
    y = df['optimized_price']
    
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model trained and saved as model.pkl")

if __name__ == "__main__":
    train()