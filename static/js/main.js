// ==========================================================================
// ACADPULSE — SYSTEM ENGINE, ROLE AUTH & CROSS-TAB STORE
// ==========================================================================

function showToast(message, type = 'primary') {
  const toastEl = document.getElementById('liveToast');
  if (!toastEl) return;
  const msgEl = document.getElementById('toastMessage');
  if (msgEl) msgEl.textContent = message;

  toastEl.className = `toast align-items-center text-bg-${type} border-0 shadow-lg`;
  const toast = new bootstrap.Toast(toastEl, { delay: 3500 });
  toast.show();
}

// Role-Based Session Manager (Admin/HOD, Faculty, Student)
const AcadPulseAuth = {
  KEY: 'acadpulse_auth_v1',
  getSession() {
    try {
      const raw = localStorage.getItem(this.KEY);
      if (raw) return JSON.parse(raw);
    } catch {}
    return { role: 'faculty', label: 'Faculty Advisor', prn: '' };
  },
  setSession(role, label, prn = '') {
    const sess = { role, label, prn };
    try { localStorage.setItem(this.KEY, JSON.stringify(sess)); } catch {}
    this.applyRoleUI();
    window.dispatchEvent(new CustomEvent('acadpulse-role-changed', { detail: sess }));
    return sess;
  },
  isAdmin() { return this.getSession().role === 'admin'; },
  isStaff() {
    const r = this.getSession().role;
    return r === 'admin' || r === 'faculty';
  },
  isStudent() { return this.getSession().role === 'student'; },
  applyRoleUI() {
    const sess = this.getSession();
    const badge = document.getElementById('navRoleLabel');
    if (badge) {
      badge.textContent = sess.role === 'admin' ? 'HOD / Admin' : (sess.role === 'student' ? 'Student' : 'Faculty');
    }
    document.querySelectorAll('[data-role-admin]').forEach(el => {
      el.classList.toggle('d-none', sess.role !== 'admin');
    });
    document.querySelectorAll('[data-role-staff]').forEach(el => {
      el.classList.toggle('d-none', sess.role === 'student');
    });
    document.querySelectorAll('[data-role-locked-msg]').forEach(el => {
      el.classList.toggle('d-none', sess.role === 'admin');
    });
  }
};

// Shared local delta store so edits, audit logs, condonations & interventions persist across serverless containers
const AcadPulseStore = {
  KEY: 'acadpulse_patch_v1',
  _empty() {
    return { updated: {}, added: {}, deleted: [], divisions: [], audit_logs: [], interventions: {}, condonations: {} };
  },
  _read() {
    try {
      const raw = localStorage.getItem(this.KEY);
      if (!raw) return this._empty();
      const p = JSON.parse(raw);
      return {
        updated: p.updated || {},
        added: p.added || {},
        deleted: Array.isArray(p.deleted) ? p.deleted : [],
        divisions: Array.isArray(p.divisions) ? p.divisions : [],
        audit_logs: Array.isArray(p.audit_logs) ? p.audit_logs : [],
        interventions: p.interventions || {},
        condonations: p.condonations || {}
      };
    } catch {
      return this._empty();
    }
  },
  _write(patch) {
    try {
      localStorage.setItem(this.KEY, JSON.stringify(patch));
    } catch (e) {
      console.warn('AcadPulseStore write failed:', e);
    }
  },
  _mergeFields(target, fields) {
    for (const [k, v] of Object.entries(fields || {})) {
      if (k === 'marks' && v && typeof v === 'object') {
        target.marks = target.marks || {};
        for (const [sub, m] of Object.entries(v)) {
          target.marks[sub] = { ...(target.marks[sub] || {}), ...m };
        }
      } else {
        target[k] = v;
      }
    }
  },
  _pushAudit(patch, prn, name, target, detail) {
    const sess = AcadPulseAuth.getSession();
    const now = new Date();
    const ts = now.toISOString().replace('T', ' ').slice(0, 19);
    patch.audit_logs.unshift({
      id: `AUD-${Date.now()}-${Math.floor(Math.random() * 1000)}`,
      timestamp: ts,
      actor: sess.label || sess.role,
      prn: String(prn),
      name: name || String(prn),
      target,
      detail
    });
    patch.audit_logs = patch.audit_logs.slice(0, 80);
  },
  recordUpdate(prn, fields, auditMeta = null) {
    const key = String(prn);
    const patch = this._read();
    if (patch.added[key]) {
      this._mergeFields(patch.added[key], fields);
    } else {
      patch.updated[key] = patch.updated[key] || {};
      this._mergeFields(patch.updated[key], fields);
    }
    if (auditMeta) {
      this._pushAudit(patch, key, auditMeta.name, auditMeta.target, auditMeta.detail);
    }
    this._write(patch);
  },
  recordBatchUpdate(updates, auditLabel = 'Bulk Marks Commit') {
    const patch = this._read();
    for (const item of updates || []) {
      const key = String(item.prn || '');
      if (!key) continue;
      const fields = { ...item };
      delete fields.prn;
      if (patch.added[key]) {
        this._mergeFields(patch.added[key], fields);
      } else {
        patch.updated[key] = patch.updated[key] || {};
        this._mergeFields(patch.updated[key], fields);
      }
    }
    this._pushAudit(patch, 'BATCH', `${(updates || []).length} Students`, auditLabel, `Updated ${(updates || []).length} student record(s)`);
    this._write(patch);
  },
  recordAdd(student) {
    const key = String(student.prn || '');
    if (!key) return;
    const patch = this._read();
    patch.deleted = patch.deleted.filter(d => String(d) !== key);
    patch.added[key] = student;
    this._pushAudit(patch, key, student.name, 'Student Enrolled', `Division ${student.division || 'A'}`);
    this._write(patch);
  },
  recordDelete(prn) {
    const key = String(prn);
    const patch = this._read();
    delete patch.added[key];
    delete patch.updated[key];
    if (!patch.deleted.includes(key)) patch.deleted.push(key);
    this._pushAudit(patch, key, key, 'Student Removed', 'Removed from active cohort');
    this._write(patch);
  },
  recordDivision(divName) {
    const clean = String(divName || '').trim().toUpperCase();
    if (!clean) return;
    const patch = this._read();
    if (!patch.divisions.includes(clean)) {
      patch.divisions.push(clean);
      this._pushAudit(patch, 'DIV', `Division ${clean}`, 'Division Created', `Added Division ${clean}`);
      this._write(patch);
    }
  },
  recordCondonation(prn, name, granted, reason) {
    const key = String(prn);
    const patch = this._read();
    patch.condonations[key] = { granted: !!granted, reason: reason || '' };
    this._pushAudit(patch, key, name, 'Attendance Condonation', granted ? `Granted (${reason || 'Approved'})` : 'Revoked');
    this._write(patch);
  },
  recordIntervention(prn, name, type, payloadObj, baselineScore) {
    const key = String(prn);
    const patch = this._read();
    const cur = patch.interventions[key] || { alerts: [], actions: [], baseline_score: null };
    if (cur.baseline_score === null && baselineScore !== undefined) {
      cur.baseline_score = baselineScore;
    }
    if (type === 'alert') {
      cur.alerts.unshift(payloadObj);
      this._pushAudit(patch, key, name, `Alert (${payloadObj.channel})`, payloadObj.message || 'Alert sent');
    } else if (type === 'action') {
      cur.actions.unshift(payloadObj);
      this._pushAudit(patch, key, name, 'Mentor Action Logged', payloadObj.note);
    }
    patch.interventions[key] = cur;
    this._write(patch);
  },
  clearAll() {
    try { localStorage.removeItem(this.KEY); } catch {}
  },
  hasEdits() {
    const p = this._read();
    return (
      Object.keys(p.updated).length > 0 ||
      Object.keys(p.added).length > 0 ||
      p.deleted.length > 0 ||
      p.divisions.length > 0 ||
      p.audit_logs.length > 0 ||
      Object.keys(p.interventions).length > 0 ||
      Object.keys(p.condonations).length > 0
    );
  },
  getHeader() {
    if (!this.hasEdits()) return null;
    return JSON.stringify(this._read());
  }
};

async function syncDivisionSelects(selectConfigs) {
  try {
    const res = await apiFetch('/api/divisions/list');
    if (res.status !== 'success') return ['A', 'B'];
    const divs = res.data || ['A', 'B'];
    for (const cfg of selectConfigs || []) {
      const el = document.getElementById(cfg.id);
      if (!el) continue;
      const prev = el.value;
      const opts = [];
      if (cfg.includeAll) {
        opts.push(`<option value="ALL">All Divisions (${divs.join(', ')})</option>`);
      }
      for (const d of divs) {
        opts.push(`<option value="${d}">Division ${d}</option>`);
      }
      el.innerHTML = opts.join('');
      if (prev && (prev === 'ALL' || divs.includes(prev))) {
        el.value = prev;
      }
    }
    return divs;
  } catch (e) {
    return ['A', 'B'];
  }
}

async function apiFetch(url, options = {}) {
  try {
    const patchHeader = AcadPulseStore.getHeader();
    const sess = AcadPulseAuth.getSession();
    const extraHeaders = {
      'X-AcadPulse-Role': sess.label || sess.role || 'Faculty',
      ...(patchHeader ? { 'X-AcadPulse-Patch': patchHeader } : {})
    };
    const res = await fetch(url, {
      cache: 'no-store',
      headers: {
        'Content-Type': 'application/json',
        ...extraHeaders,
        ...(options.headers || {})
      },
      ...options
    });
    if (!res.ok) {
      throw new Error(`HTTP error ${res.status}`);
    }
    return await res.json();
  } catch (err) {
    console.error('API Error:', err);
    showToast(`Request failed: ${err.message}`, 'danger');
    throw err;
  }
}

// Scroll-Reveal Observer
let scrollObserver = null;
function initScrollReveal(scope = document) {
  if (!('IntersectionObserver' in window)) {
    scope.querySelectorAll('.reveal-on-scroll').forEach(el => el.classList.add('revealed'));
    return;
  }
  if (!scrollObserver) {
    scrollObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          scrollObserver.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -40px 0px', threshold: 0.08 });
  }
  scope.querySelectorAll('.reveal-on-scroll').forEach(el => {
    const rect = el.getBoundingClientRect();
    if (rect.top < window.innerHeight) {
      el.classList.add('revealed');
    } else {
      scrollObserver.observe(el);
    }
  });
}

document.addEventListener('DOMContentLoaded', () => {
  initScrollReveal();
  AcadPulseAuth.applyRoleUI();

  // Role login modal submit buttons
  document.querySelectorAll('.role-switch-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const role = btn.dataset.role;
      const label = btn.dataset.label;
      const prn = document.getElementById('studentRolePrn')?.value?.trim() || '1251070718';
      AcadPulseAuth.setSession(role, label, role === 'student' ? prn : '');
      const modalEl = document.getElementById('roleLoginModal');
      if (modalEl && typeof bootstrap !== 'undefined') {
        bootstrap.Modal.getInstance(modalEl)?.hide();
      }
      showToast(`Signed in as ${label}`, 'success');
      if (role === 'student' && !window.location.pathname.includes('/student-profile')) {
        window.location.href = `/student-profile?prn=${encodeURIComponent(prn)}`;
      }
    });
  });
});
