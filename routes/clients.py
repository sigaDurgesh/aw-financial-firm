from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.client import get_all_clients, get_client, create_client, update_client, delete_client
from models.account import add_account, update_account, delete_account

bp = Blueprint('clients', __name__)

@bp.route('/')
def index():
    clients = get_all_clients()
    return render_template('clients/list.html', clients=clients)

@bp.route('/clients/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        data = request.form
        client_id = create_client(data)
        
        # Parse accounts
        i = 0
        while f'owner_{i}' in data:
            if data.get(f'account_type_{i}'):
                account_data = {
                    'owner': data[f'owner_{i}'],
                    'category': data[f'category_{i}'],
                    'account_type': data[f'account_type_{i}'],
                    'last_four': data.get(f'last_four_{i}', ''),
                    'interest_rate': data.get(f'interest_rate_{i}', ''),
                    'property_address': data.get(f'property_address_{i}', ''),
                    'sort_order': data.get(f'sort_order_{i}', 0)
                }
                add_account(client_id, account_data)
            i += 1
            
        flash('Client created successfully.', 'success')
        return redirect(url_for('clients.index'))
        
    return render_template('clients/new.html')

@bp.route('/clients/<int:id>/edit', methods=['GET', 'POST'])
def edit(id):
    client, accounts = get_client(id)
    if not client:
        flash('Client not found.', 'error')
        return redirect(url_for('clients.index'))
        
    if request.method == 'POST':
        update_client(id, request.form)
        flash('Client updated successfully.', 'success')
        return redirect(url_for('clients.index'))
        
    return render_template('clients/edit.html', client=client, accounts=accounts)

@bp.route('/clients/<int:id>/delete', methods=['POST'])
def delete(id):
    delete_client(id)
    flash('Client deleted.', 'success')
    return redirect(url_for('clients.index'))

@bp.route('/clients/<int:id>/accounts/add', methods=['POST'])
def account_add(id):
    add_account(id, request.form)
    flash('Account added.', 'success')
    return redirect(url_for('clients.edit', id=id))

@bp.route('/clients/<int:id>/accounts/<int:acid>/delete', methods=['POST'])
def account_delete(id, acid):
    delete_account(acid)
    flash('Account deleted.', 'success')
    return redirect(url_for('clients.edit', id=id))
