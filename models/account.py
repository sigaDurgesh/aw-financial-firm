from models.database import get_db

def add_account(client_id, data):
    db = get_db()
    cur = db.execute("""
        INSERT INTO accounts
            (client_id, owner, category, account_type, last_four, interest_rate, property_address, sort_order)
        VALUES (?,?,?,?,?,?,?,?)
    """, (
        client_id,
        data['owner'],
        data['category'],
        data['account_type'].strip(),
        data.get('last_four', '').strip() or None,
        float(data['interest_rate']) if data.get('interest_rate') else None,
        data.get('property_address', '').strip() or None,
        int(data.get('sort_order', 0)),
    ))
    account_id = cur.lastrowid
    db.commit()
    db.close()
    return account_id

def update_account(account_id, data):
    db = get_db()
    db.execute("""
        UPDATE accounts SET
            owner            = ?,
            category         = ?,
            account_type     = ?,
            last_four        = ?,
            interest_rate    = ?,
            property_address = ?
        WHERE id = ?
    """, (
        data['owner'], data['category'],
        data['account_type'].strip(),
        data.get('last_four', '').strip() or None,
        float(data['interest_rate']) if data.get('interest_rate') else None,
        data.get('property_address', '').strip() or None,
        account_id,
    ))
    db.commit()
    db.close()

def delete_account(account_id):
    db = get_db()
    db.execute("DELETE FROM accounts WHERE id = ?", (account_id,))
    db.commit()
    db.close()
