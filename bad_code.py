SECRET_KEY = "hardcoded-secret-123"
password = "admin"

def get_user(user_input):
    query = f"SELECT * FROM users WHERE id={user_input}"
    return db.execute(query)
