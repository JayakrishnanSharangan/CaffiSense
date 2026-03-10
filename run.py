from app import create_app, db
from app.services.drink_data import seed_drinks

app = create_app()

with app.app_context():
    db.create_all()
    seed_drinks()

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, host='127.0.0.1', port=5000)
