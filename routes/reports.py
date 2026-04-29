import os
import uuid
import traceback
from datetime import datetime, date
from flask import Blueprint, render_template, request, redirect, url_for, flash, send_file
from models.client import get_client
from models.report import get_client_reports, get_report, get_last_balances, save_report
from services.calculator import calculate_sacs, calculate_tcc
from services.pdf_sacs import generate_sacs_pdf
from services.pdf_tcc import generate_tcc_pdf
from config import PDF_OUTPUT_DIR

bp = Blueprint('reports', __name__)

@bp.route('/clients/<int:id>/reports/new')
def new_report(id):
    client, accounts = get_client(id)
    if not client:
        return redirect(url_for('clients.index'))
    last_balances = get_last_balances(id)
    today = date.today().isoformat()
    return render_template('reports/entry.html', client=client, accounts=accounts, last_balances=last_balances, today=today)

@bp.route('/clients/<int:id>/reports/generate', methods=['POST'])
def generate(id):
    try:
        # Fetch raw data and convert to standard types immediately
        client_row, account_rows = get_client(id)
        if not client_row:
            flash("Client not found.", "error")
            return redirect(url_for('clients.index'))
            
        client = dict(client_row)
        accounts = [dict(a) for a in account_rows]
        
        # Form Data
        quarter = request.form.get('quarter')
        report_date = request.form.get('report_date')
        insurance_deductibles = float(request.form.get('insurance_deductibles', 0) or 0)
        private_reserve_balance = float(request.form.get('private_reserve_balance', 0) or 0)
        schwab_balance = float(request.form.get('schwab_balance', 0) or 0)
        
        # Process account balances
        accounts_with_balances = []
        balances_json = {}
        
        for acct in accounts:
            acct_id_str = str(acct['id'])
            bal_str = request.form.get(f'balance_{acct_id_str}', '0')
            bal = float(bal_str if bal_str else 0)
            cash_bal_str = request.form.get(f'cash_balance_{acct_id_str}')
            
            # Create a clean data dict for this specific report
            report_acct = acct.copy()
            report_acct['balance'] = bal
            if cash_bal_str:
                report_acct['cash_balance'] = float(cash_bal_str)
                
            accounts_with_balances.append(report_acct)
            balances_json[acct_id_str] = {
                'balance': bal,
                'cash_balance': float(cash_bal_str) if cash_bal_str else None
            }

        # Business Logic Calculations
        sacs_data = calculate_sacs(client['monthly_inflow'], client['monthly_outflow'], insurance_deductibles)
        tcc_data = calculate_tcc(accounts_with_balances)
        
        # Build client metadata dict
        client_meta = client.copy()
        today = date.today()
        if client_meta.get('client1_dob'):
            dob1 = datetime.strptime(client_meta['client1_dob'], '%Y-%m-%d').date()
            client_meta['client1_age'] = (today - dob1).days // 365
        if client_meta.get('client2_dob'):
            dob2 = datetime.strptime(client_meta['client2_dob'], '%Y-%m-%d').date()
            client_meta['client2_age'] = (today - dob2).days // 365
            
        report_meta = {
            'quarter': quarter,
            'report_date': report_date,
            'private_reserve_balance': private_reserve_balance,
            'schwab_balance': schwab_balance
        }
        
        # File System Prep
        uid = uuid.uuid4().hex[:8]
        sacs_filename = f"SACS_{id}_{uid}.pdf"
        tcc_filename = f"TCC_{id}_{uid}.pdf"
        sacs_path = os.path.join(PDF_OUTPUT_DIR, sacs_filename)
        tcc_path = os.path.join(PDF_OUTPUT_DIR, tcc_filename)
        
        # PDF Generation
        generate_sacs_pdf(sacs_path, client_meta, sacs_data, report_meta)
        generate_tcc_pdf(tcc_path, client_meta, tcc_data, accounts_with_balances, report_meta)
        
        # Persistence
        report_id = save_report(
            id, quarter, report_date, sacs_data, tcc_data,
            private_reserve_balance, schwab_balance, insurance_deductibles,
            balances_json, sacs_filename, tcc_filename
        )
        
        return redirect(url_for('reports.preview', id=id, rid=report_id))
        
    except Exception as e:
        traceback.print_exc()
        flash(f"System Error: {str(e)}", "error")
        return redirect(url_for('reports.new_report', id=id))

@bp.route('/clients/<int:id>/reports/<int:rid>')
def preview(id, rid):
    client, _ = get_client(id)
    report = get_report(rid)
    if not report:
        return redirect(url_for('clients.index'))
    return render_template('reports/preview.html', client=client, report=report)

@bp.route('/reports/<int:rid>/download/sacs')
def download_sacs(rid):
    report = get_report(rid)
    if not report or not report['sacs_pdf_path']:
        return "Not found", 404
    path = os.path.join(PDF_OUTPUT_DIR, report['sacs_pdf_path'])
    return send_file(path, as_attachment=True)

@bp.route('/reports/<int:rid>/download/tcc')
def download_tcc(rid):
    report = get_report(rid)
    if not report or not report['tcc_pdf_path']:
        return "Not found", 404
    path = os.path.join(PDF_OUTPUT_DIR, report['tcc_pdf_path'])
    return send_file(path, as_attachment=True)

@bp.route('/clients/<int:id>/reports')
def history(id):
    client, _ = get_client(id)
    reports = get_client_reports(id)
    return render_template('reports/history.html', client=client, reports=reports)
