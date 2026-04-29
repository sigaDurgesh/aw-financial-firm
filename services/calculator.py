def calculate_sacs(monthly_inflow, monthly_outflow, insurance_deductibles=0.0):
    """
    SACS math. Rules are fixed — do not modify these formulas.
    - Excess = Inflow - Outflow  (can be negative if client overspends)
    - Private Reserve Target = (6 * monthly_outflow) + insurance_deductibles
    """
    inflow   = float(monthly_inflow)
    outflow  = float(monthly_outflow)
    deduct   = float(insurance_deductibles or 0)
    excess   = inflow - outflow
    pr_target = (6.0 * outflow) + deduct
    return {
        'inflow':                  inflow,
        'outflow':                 outflow,
        'excess':                  excess,
        'private_reserve_target':  pr_target,
        'insurance_deductibles':   deduct,
    }

def calculate_tcc(accounts_with_balances):
    """
    TCC math. Rules are fixed — do not modify these rules.

    accounts_with_balances: list of dicts, each having:
        category:  'retirement' | 'non_retirement' | 'trust' | 'liability'
        owner:     'client1' | 'client2' | 'joint'
        balance:   float

    RULES:
    - Retirement totals are SPLIT by owner (client1 vs client2).
      Joint retirement accounts go to client1 by convention.
    - Non-retirement total includes 'joint' accounts. NEVER includes trust.
    - Grand Total = C1 Retirement + C2 Retirement + Non-Retirement + Trust
    - Liabilities total is SEPARATE. Never subtracted from anything.
    """
    c1_retirement  = 0.0
    c2_retirement  = 0.0
    non_retirement = 0.0
    trust_total    = 0.0
    liabilities    = 0.0

    for acct in accounts_with_balances:
        bal = float(acct.get('balance') or 0)
        cat = acct['category']
        own = acct['owner']

        if cat == 'retirement':
            if own == 'client2':
                c2_retirement += bal
            else:                          # client1 or joint
                c1_retirement += bal
        elif cat == 'non_retirement':
            non_retirement += bal          # includes joint — excludes trust
        elif cat == 'trust':
            trust_total += bal
        elif cat == 'liability':
            liabilities += bal

    grand_total = c1_retirement + c2_retirement + non_retirement + trust_total

    return {
        'client1_retirement':  c1_retirement,
        'client2_retirement':  c2_retirement,
        'non_retirement':      non_retirement,
        'trust':               trust_total,
        'liabilities':         liabilities,
        'grand_total':         grand_total,
    }
