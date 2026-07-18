const $ = (q) => document.querySelector(q);
const form = $('#claimForm');
const results = $('#results');

async function health() {
  try {
    const data = await fetch('/api/health').then(r => r.json());
    const mode = $('#mode');
    mode.className = `mode ${data.live_model_available ? 'live' : 'offline'}`;
    mode.querySelector('span').textContent = data.live_model_available ? `${data.model} ready` : 'sample mode · key absent';
  } catch { $('#mode span').textContent = 'instrument unreachable'; }
}

function render(data) {
  const a = data.analysis;
  results.hidden = false;
  $('#resultMode').textContent = data.mode === 'live' ? `SPECIMEN / ${data.model || 'GPT-5.6'}` : 'SPECIMEN / LOCKED FIXTURE';
  $('#summary').textContent = a.claim_summary;
  $('#receipt').textContent = data.receipt.receipt_sha256;
  $('#claimParts').innerHTML = a.claim_parts.map(x => `<span>${escapeHtml(x)}</span>`).join('');
  $('#wounds').innerHTML = a.wounds.map((w, i) => `<article class="wound">
    <div class="num">${String(i + 1).padStart(2, '0')}</div>
    <div><p class="tag">${escapeHtml(w.severity)} · ${escapeHtml(w.wound_type.replaceAll('_',' '))}</p><h3>${escapeHtml(w.claim_part)}</h3><p>${escapeHtml(w.why_it_matters)}</p><p><strong>Smallest falsifier:</strong> ${escapeHtml(w.smallest_falsifier)}</p></div>
    <div><p class="tag">Reality test</p><p class="test">${escapeHtml(w.reality_test)}</p></div>
  </article>`).join('');
  $('#survivors').innerHTML = a.surviving_evidence.map(x => `<li>${escapeHtml(x)}</li>`).join('');
  $('#nextAction').textContent = a.next_action;
  $('#authority').textContent = a.authority_boundary;
  results.scrollIntoView({behavior:'smooth', block:'start'});
}

function escapeHtml(value) { const d=document.createElement('div'); d.textContent=String(value); return d.innerHTML; }

async function submit(body, button) {
  button.disabled = true;
  const old = button.querySelector('span')?.textContent;
  if (button.querySelector('span')) button.querySelector('span').textContent = 'Hunting…';
  try {
    const response = await fetch('/api/analyze', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body)});
    const data = await response.json();
    if (!response.ok || !data.ok) throw new Error((data.errors || ['analysis_failed']).join(', '));
    render(data);
  } catch (error) {
    results.hidden = false;
    results.innerHTML = `<p class="error">${escapeHtml(error.message)}. Set OPENAI_API_KEY for live work or use the locked sample.</p>`;
    results.scrollIntoView({behavior:'smooth'});
  } finally { button.disabled=false; if (button.querySelector('span')) button.querySelector('span').textContent=old; }
}

form.addEventListener('submit', e => { e.preventDefault(); submit({claim:$('#claim').value,evidence:$('#evidence').value}, form.querySelector('button[type=submit]')); });
$('#sampleBtn').addEventListener('click', e => submit({sample:true}, e.currentTarget));
health();
