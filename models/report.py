import json
from models.database import get_db

def get_client_reports(client_id):
    db = get_db()
    rows = db.execute(
        "SELECT * FROM reports WHERE client_id = ? ORDER BY report_date DESC",
        (client_id,)
    ).fetchall()
    db.close()
    return [dict(row) for row in rows]

def get_report(report_id):
    db = get_db()
    row = db.execute("SELECT * FROM reports WHERE id = ?", (report_id,)).fetchone()
    db.close()
    return dict(row) if row else None

def get_last_balances(client_id):
    """Return the balances_json dict from the most recent report for this client."""
    db = get_db()
    row = db.execute(
        "SELECT balances_json FROM reports WHERE client_id = ? ORDER BY report_date DESC LIMIT 1",
        (client_id,)
    ).fetchone()
    db.close()
    if row and row['balances_json']:
        return json.loads(row['balances_json'])
    return {}

def save_report(client_id, quarter, report_date, sacs_data, tcc_data,
                private_reserve_balance, schwab_balance, insurance_deductibles,
                balances_json, sacs_pdf_path, tcc_pdf_path):
    db = get_db()
    cur = db.execute("""
        INSERT INTO reports (
            client_id, quarter, report_date,
            inflow, outflow, excess,
            private_reserve_balance, private_reserve_target,
            schwab_balance, insurance_deductibles,
            balances_json,
            total_client1_retirement, total_client2_retirement,
            total_non_retirement, total_trust, total_liabilities,
            grand_total_net_worth,
            sacs_pdf_path, tcc_pdf_path
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        client_id, quarter, report_date,
        sacs_data['inflow'], sacs_data['outflow'], sacs_data['excess'],
        private_reserve_balance, sacs_data['private_reserve_target'],
        schwab_balance, insurance_deductibles,
        json.dumps(balances_json),
        tcc_data['client1_retirement'], tcc_data.get('client2_retirement', 0),
        tcc_data['non_retirement'], tcc_data['trust'], tcc_data['liabilities'],
        tcc_data['grand_total'],
        sacs_pdf_path, tcc_pdf_path,
    ))
    report_id = cur.lastrowid
    db.commit()
    db.close()
    return report_id
