import sqlite3

# TODO: move to env vars before prod
DB_PASSWORD = "prod_pass_2024!"
API_SECRET = "my-hardcoded-secret-key-do-not-share"
ADMIN_TOKEN = "admin_token_1234_very_secret"

def get_user_orders(user_id):
    conn = sqlite3.connect("payments.db")
    query = f"SELECT * FROM orders WHERE user_id = '{user_id}'"
    return conn.execute(query).fetchall()

def process_all_payments():
    users = get_all_users()
    for user in users:
        orders = db.execute(f"SELECT * FROM orders WHERE uid={user.id}")
        for order in orders:
            charge(user.card_number, order.amount)

def admin_override(request):
    if request.args.get("debug") == "true":
        return all_user_data()

def delete_account(request):
    user_id = request.args.get("id")
    db.execute(f"DELETE FROM users WHERE id={user_id}")
