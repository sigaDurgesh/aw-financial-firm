from models.database import get_db

def get_all_clients():
    db = get_db()
    rows = db.execute("""
        SELECT c.*,
               MAX(r.report_date) as last_report_date,
               COUNT(r.id)        as report_count
        FROM clients c
        LEFT JOIN reports r ON r.client_id = c.id
        GROUP BY c.id
        ORDER BY c.client1_last_name ASC
    """).fetchall()
    db.close()
    return [dict(row) for row in rows]

def get_client(client_id):
    db = get_db()
    client_row = db.execute("SELECT * FROM clients WHERE id = ?", (client_id,)).fetchone()
    account_rows = db.execute(
        "SELECT * FROM accounts WHERE client_id = ? ORDER BY category, sort_order, id",
        (client_id,)
    ).fetchall()
    db.close()
    client = dict(client_row) if client_row else None
    accounts = [dict(row) for row in account_rows]
    return client, accounts

def create_client(data):
    db = get_db()
    cur = db.execute("""
        INSERT INTO clients (
            client1_first_name, client1_last_name, client1_dob, client1_ssn_last4,
            client2_first_name, client2_last_name, client2_dob, client2_ssn_last4,
            monthly_inflow, monthly_outflow, insurance_deductibles, private_reserve_target
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        data['client1_first_name'].strip(),
        data['client1_last_name'].strip(),
        data.get('client1_dob') or None,
        data.get('client1_ssn_last4') or None,
        data.get('client2_first_name', '').strip() or None,
        data.get('client2_last_name', '').strip() or None,
        data.get('client2_dob') or None,
        data.get('client2_ssn_last4') or None,
        float(data.get('monthly_inflow') or 0),
        float(data.get('monthly_outflow') or 0),
        float(data.get('insurance_deductibles') or 0),
        float(data.get('private_reserve_target') or 0),
    ))
    client_id = cur.lastrowid
    db.commit()
    db.close()
    return client_id

def update_client(client_id, data):
    db = get_db()
    db.execute("""
        UPDATE clients SET
            client1_first_name    = ?,
            client1_last_name     = ?,
            client1_dob           = ?,
            client1_ssn_last4     = ?,
            client2_first_name    = ?,
            client2_last_name     = ?,
            client2_dob           = ?,
            client2_ssn_last4     = ?,
            monthly_inflow        = ?,
            monthly_outflow       = ?,
            insurance_deductibles = ?,
            private_reserve_target= ?,
            updated_at            = datetime('now')
        WHERE id = ?
    """, (
        data['client1_first_name'].strip(),
        data['client1_last_name'].strip(),
        data.get('client1_dob') or None,
        data.get('client1_ssn_last4') or None,
        data.get('client2_first_name', '').strip() or None,
        data.get('client2_last_name', '').strip() or None,
        data.get('client2_dob') or None,
        data.get('client2_ssn_last4') or None,
        float(data.get('monthly_inflow') or 0),
        float(data.get('monthly_outflow') or 0),
        float(data.get('insurance_deductibles') or 0),
        float(data.get('private_reserve_target') or 0),
        client_id,
    ))
    db.commit()
    db.close()

def delete_client(client_id):
    db = get_db()
    db.execute("DELETE FROM clients WHERE id = ?", (client_id,))
    db.commit()
    db.close()
