CREATE TABLE IF NOT EXISTS clients (
    id                      INTEGER PRIMARY KEY AUTOINCREMENT,
    client1_first_name      TEXT    NOT NULL,
    client1_last_name       TEXT    NOT NULL,
    client1_dob             TEXT,
    client1_ssn_last4       TEXT,
    client2_first_name      TEXT,
    client2_last_name       TEXT,
    client2_dob             TEXT,
    client2_ssn_last4       TEXT,
    monthly_inflow          REAL    NOT NULL DEFAULT 0,
    monthly_outflow         REAL    NOT NULL DEFAULT 0,
    insurance_deductibles   REAL    NOT NULL DEFAULT 0,
    private_reserve_target  REAL    NOT NULL DEFAULT 0,
    created_at              TEXT    DEFAULT (datetime('now')),
    updated_at              TEXT    DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS accounts (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id        INTEGER NOT NULL REFERENCES clients(id) ON DELETE CASCADE,
    owner            TEXT    NOT NULL CHECK(owner IN ('client1','client2','joint')),
    category         TEXT    NOT NULL CHECK(category IN ('retirement','non_retirement','trust','liability')),
    account_type     TEXT    NOT NULL,
    last_four        TEXT,
    interest_rate    REAL,
    property_address TEXT,
    sort_order       INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS reports (
    id                         INTEGER PRIMARY KEY AUTOINCREMENT,
    client_id                  INTEGER NOT NULL REFERENCES clients(id),
    quarter                    TEXT    NOT NULL,
    report_date                TEXT    NOT NULL,
    inflow                     REAL,
    outflow                    REAL,
    excess                     REAL,
    private_reserve_balance    REAL,
    private_reserve_target     REAL,
    schwab_balance             REAL,
    insurance_deductibles      REAL,
    balances_json              TEXT,
    total_client1_retirement   REAL,
    total_client2_retirement   REAL,
    total_non_retirement       REAL,
    total_trust                REAL,
    total_liabilities          REAL,
    grand_total_net_worth      REAL,
    sacs_pdf_path              TEXT,
    tcc_pdf_path               TEXT,
    created_at                 TEXT    DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS report_balances (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    report_id     INTEGER NOT NULL REFERENCES reports(id) ON DELETE CASCADE,
    account_id    INTEGER NOT NULL REFERENCES accounts(id),
    balance       REAL    NOT NULL DEFAULT 0,
    cash_balance  REAL
);
