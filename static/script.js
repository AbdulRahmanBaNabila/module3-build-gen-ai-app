const form = document.getElementById('ai-form');
const messageEl = document.getElementById('message');
const modelEl = document.getElementById('model');
const submitBtn = document.getElementById('submit-btn');
const spinner = document.getElementById('spinner');
const btnText = document.getElementById('btn-text');

const responseEl = document.getElementById('response');
const durationEl = document.getElementById('duration');
const jsonEl = document.getElementById('json');
const statusDot = document.getElementById('status-dot');
const statusLabel = document.getElementById('status-label');
const metaEl = document.getElementById('meta');
const copyBtn = document.getElementById('copy-json');
const toast = document.getElementById('toast');

function setLoading(isLoading) {
  submitBtn.disabled = isLoading;
  spinner.style.display = isLoading ? 'inline-block' : 'none';
  btnText.textContent = isLoading ? 'Running…' : 'Submit';
  statusDot.className = 'dot' + (isLoading ? '' : ' ok');
  statusLabel.textContent = isLoading ? 'Running' : 'Success';
}

function setError(err) {
  statusDot.className = 'dot err';
  statusLabel.textContent = 'Error';
  responseEl.textContent = 'Error: ' + err;
}

function showToast() {
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 1400);
}

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  const message = messageEl.value.trim();
  const model = modelEl.value;

  if (!message) {
    messageEl.focus();
    return;
  }

  setLoading(true);
  statusLabel.textContent = 'Running';
  statusDot.className = 'dot';
  responseEl.textContent = '';
  durationEl.textContent = '—';
  jsonEl.textContent = '';
  metaEl.textContent = '';

  const t0 = performance.now();
  try {
    const res = await fetch('/generate', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, model })
    });
    const data = await res.json();
    const t1 = performance.now();
    const dur = (data.duration ?? ((t1 - t0) / 1000)).toFixed(2);

    if (data.error) {
      setError(data.error);
    } else {
      responseEl.textContent = data.response ?? JSON.stringify(data);
      durationEl.textContent = dur + ' seconds';
      jsonEl.textContent = JSON.stringify(data, null, 2);
      metaEl.textContent = data.model ? `Model: ${data.model}` : '';
      statusDot.className = 'dot ok';
      statusLabel.textContent = 'Success';
    }
  } catch (e) {
    setError(e.message || e);
  } finally {
    setLoading(false);
  }
});

copyBtn.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(jsonEl.textContent || '');
    showToast();
  } catch (e) {
    setError('Copy failed');
  }
});

document.addEventListener('keydown', (e) => {
  const cmdEnter = (e.metaKey || e.ctrlKey) && e.key === 'Enter';
  if (cmdEnter) form.requestSubmit();
});