from database import get_db

def checkout_logic():
    db = get_db()
    db.row_factory = None

    events = db.execute("SELECT fee FROM events").fetchall()

    # Uncomment this line initially for the crash screenshot task
    # 1 / 0

    total = 0
    for e in events:
        fee = e[0]
        
        # --- SLOW CODE START ---
        # This loop counts 1 by 1, wasting CPU cycles
        while fee > 0:
            total += 1
            fee -= 1
        # --- SLOW CODE END ---

    return total
