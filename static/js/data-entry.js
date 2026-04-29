/* data-entry.js — Live calculator for the report entry form */

const INFLOW  = parseFloat(document.getElementById('inflow-val').dataset.value) || 0;
const OUTFLOW = parseFloat(document.getElementById('outflow-val').dataset.value) || 0;

function formatCurrency(n) {
  return '$' + Math.round(n).toLocaleString('en-US');
}

function sumBySelector(selector) {
  let total = 0;
  document.querySelectorAll(selector).forEach(function(el) {
    const val = parseFloat(el.value);
    if (!isNaN(val)) total += val;
  });
  return total;
}

function recalculate() {
  const deductEl = document.getElementById('insurance_deductibles');
  const deduct = deductEl ? (parseFloat(deductEl.value) || 0) : 0;

  // SACS
  const excess   = INFLOW - OUTFLOW;
  const prTarget = (6 * OUTFLOW) + deduct;

  const excessEl = document.getElementById('excess-display');
  const prEl     = document.getElementById('pr-target-display');
  if (excessEl) excessEl.textContent = formatCurrency(excess);
  if (prEl)     prEl.textContent     = formatCurrency(prTarget);

  // TCC — retirement split by owner
  let c1Ret = 0;
  let c2Ret = 0;
  let nonRet = 0;
  let trust = 0;
  let liab = 0;

  document.querySelectorAll('input[data-category]').forEach(function(el) {
    const val = parseFloat(el.value) || 0;
    const cat = el.dataset.category;
    const own = el.dataset.owner;

    if (cat === 'retirement') {
      if (own === 'client2') {
        c2Ret += val;
      } else {
        c1Ret += val;
      }
    } else if (cat === 'non_retirement') {
      nonRet += val;
    } else if (cat === 'trust') {
      trust += val;
    } else if (cat === 'liability') {
      liab += val;
    }
  });

  const grandTotal = c1Ret + c2Ret + nonRet + trust;

  // Add SACS balances to Non-Retirement for live total
  const prBal = parseFloat(document.getElementById('private_reserve_balance').value) || 0;
  const schwabBal = parseFloat(document.getElementById('schwab_balance').value) || 0;
  
  const finalNonRet = nonRet + prBal + schwabBal;
  const finalGrandTotal = c1Ret + c2Ret + finalNonRet + trust;

  const setEl = function(id, val) {
    const el = document.getElementById(id);
    if (el) el.textContent = formatCurrency(val);
  };

  setEl('c1ret-display',  c1Ret);
  setEl('c2ret-display',  c2Ret);
  setEl('nonret-display', finalNonRet);
  setEl('trust-display',  trust);
  setEl('grand-display',  finalGrandTotal);
  setEl('liab-display',   liab);
}

// Attach event listeners
document.addEventListener('DOMContentLoaded', function() {
  // All inputs inside the form: trigger recalculate
  document.querySelectorAll('#report-form input').forEach(function(el) {
    el.addEventListener('input', recalculate);
    el.addEventListener('change', recalculate);
  });

  // Initial calculation
  recalculate();

  // Form validation on submit
  const form = document.getElementById('report-form');
  const errorMsg = document.getElementById('form-error-msg');

  if (form) {
    form.addEventListener('submit', function(e) {
      const required = document.querySelectorAll('.balance-required');
      let hasError = false;

      required.forEach(function(el) {
        el.classList.remove('input-error');
        if (el.value === '' || isNaN(parseFloat(el.value))) {
          el.classList.add('input-error');
          hasError = true;
        }
      });

      if (hasError) {
        e.preventDefault();
        if (errorMsg) {
          errorMsg.style.display = 'block';
          errorMsg.textContent = 'Please fill in all required balance fields before generating the report.';
          errorMsg.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      } else {
        if (errorMsg) errorMsg.style.display = 'none';
      }
    });
  }
});
