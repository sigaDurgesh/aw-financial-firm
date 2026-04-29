from app import app
from models.client import create_client
from models.account import add_account

with app.app_context():
    cid = create_client({
        'client1_first_name':    'James',
        'client1_last_name':     'Morrison',
        'client1_dob':           '1965-03-15',
        'client1_ssn_last4':     '4821',
        'client2_first_name':    'Patricia',
        'client2_last_name':     'Morrison',
        'client2_dob':           '1967-09-22',
        'client2_ssn_last4':     '7304',
        'monthly_inflow':        15000,
        'monthly_outflow':       11000,
        'insurance_deductibles': 3500,
        'private_reserve_target': 0,
    })
    add_account(cid, {'owner':'client1','category':'retirement',    'account_type':'IRA',              'last_four':'3821','sort_order':0})
    add_account(cid, {'owner':'client1','category':'retirement',    'account_type':'Roth IRA',          'last_four':'4492','sort_order':1})
    add_account(cid, {'owner':'client2','category':'retirement',    'account_type':'401K',              'last_four':'9913','sort_order':0})
    add_account(cid, {'owner':'joint',  'category':'non_retirement','account_type':'Schwab Brokerage',  'last_four':'2201','sort_order':0})
    add_account(cid, {'owner':'client1','category':'trust',         'account_type':'Primary Residence', 'property_address':'1842 Peachtree Rd NE, Atlanta, GA 30309','sort_order':0})
    add_account(cid, {'owner':'client1','category':'liability',     'account_type':'Mortgage',          'last_four':'5502','interest_rate':3.875,'sort_order':0})
    add_account(cid, {'owner':'client2','category':'liability',     'account_type':'Auto Loan',         'last_four':'7721','interest_rate':6.25, 'sort_order':1})
    print(f'Seed client created with id={cid}')
