/* client-form.js — Dynamic account rows for new client form */

let accountCount = 0;

function addAccount() {
  const idx = accountCount;
  accountCount++;

  const container = document.getElementById('account-list');
  const row = document.createElement('div');
  row.className = 'account-row';
  row.dataset.index = idx;

  row.innerHTML = `
    <div class="form-field">
      <label>Owner</label>
      <select name="owner_${idx}" id="owner_${idx}">
        <option value="client1">Client 1</option>
        <option value="client2">Client 2</option>
        <option value="joint">Joint</option>
      </select>
    </div>
    <div class="form-field">
      <label>Category</label>
      <select name="category_${idx}" id="category_${idx}" onchange="updateConditionalFields(this, ${idx})">
        <option value="retirement">Retirement</option>
        <option value="non_retirement">Non-Retirement</option>
        <option value="trust">Trust</option>
        <option value="liability">Liability</option>
      </select>
    </div>
    <div class="form-field">
      <label>Account Type</label>
      <input type="text" name="account_type_${idx}" id="account_type_${idx}" placeholder="e.g. Roth IRA" />
    </div>
    <div class="form-field">
      <label>Last 4 of Account #</label>
      <input type="text" name="last_four_${idx}" id="last_four_${idx}" maxlength="4" placeholder="4321" />
    </div>
    <div class="form-field" id="rate_field_${idx}" style="display:none;">
      <label>Interest Rate %</label>
      <input type="number" name="interest_rate_${idx}" id="interest_rate_${idx}" step="0.01" placeholder="3.875" />
    </div>
    <div class="form-field" id="addr_field_${idx}" style="display:none;">
      <label>Property Address</label>
      <input type="text" name="property_address_${idx}" id="property_address_${idx}" placeholder="123 Main St..." />
    </div>
    <div class="form-field remove-btn">
      <label>&nbsp;</label>
      <button type="button" class="btn btn-danger btn-sm" onclick="removeAccount(${idx})">Remove</button>
    </div>
  `;

  container.appendChild(row);
}

function removeAccount(idx) {
  const row = document.querySelector(`.account-row[data-index="${idx}"]`);
  if (row) row.remove();
}

function updateConditionalFields(selectEl, idx) {
  const cat = selectEl.value;
  const rateField = document.getElementById(`rate_field_${idx}`);
  const addrField = document.getElementById(`addr_field_${idx}`);

  if (cat === 'liability') {
    if (rateField) rateField.style.display = 'flex';
    if (addrField) addrField.style.display = 'none';
  } else if (cat === 'trust') {
    if (rateField) rateField.style.display = 'none';
    if (addrField) addrField.style.display = 'flex';
  } else {
    if (rateField) rateField.style.display = 'none';
    if (addrField) addrField.style.display = 'none';
  }
}

document.addEventListener('DOMContentLoaded', function () {
  // Add one blank row on load
  addAccount();
});
