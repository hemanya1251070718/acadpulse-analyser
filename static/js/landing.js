// ==========================================================================
// ACADPULSE LANDING / FACULTY OVERVIEW — PRIVACY-SAFE INSTITUTIONAL TELEMETRY
// ==========================================================================

document.addEventListener('DOMContentLoaded', () => {
  initStickyHeader();
  initMobileDrawer();
  initScrollReveals();
  hydrateOverviewTelemetry();
});

function initStickyHeader() {
  const header = document.getElementById('lpHeader');
  if (!header) return;
  const onScroll = () => {
    header.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
}

function initMobileDrawer() {
  const openBtn = document.getElementById('lpMobileOpen');
  const closeBtn = document.getElementById('lpMobileClose');
  const drawer = document.getElementById('lpMobileDrawer');
  if (!openBtn || !closeBtn || !drawer) return;

  const closeDrawer = () => {
    drawer.classList.remove('is-open');
    openBtn.setAttribute('aria-expanded', 'false');
    document.body.style.overflow = '';
  };

  openBtn.addEventListener('click', () => {
    drawer.classList.add('is-open');
    openBtn.setAttribute('aria-expanded', 'true');
    document.body.style.overflow = 'hidden';
  });
  closeBtn.addEventListener('click', closeDrawer);
  drawer.addEventListener('click', (e) => {
    if (e.target === drawer) closeDrawer();
  });
  drawer.querySelectorAll('a').forEach(link => link.addEventListener('click', closeDrawer));
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) closeDrawer();
  });
}

function initScrollReveals() {
  const items = document.querySelectorAll('.lp-reveal');
  if (!('IntersectionObserver' in window)) {
    items.forEach(el => el.classList.add('is-visible'));
    return;
  }
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.1, rootMargin: '0px 0px -40px 0px' }
  );
  items.forEach(el => observer.observe(el));
}

async function hydrateOverviewTelemetry() {
  try {
    const headers = {};
    try {
      const rawPatch = localStorage.getItem('acadpulse_patch_v1');
      if (rawPatch) headers['X-AcadPulse-Patch'] = rawPatch;
    } catch {}
    const res = await fetch('/api/dashboard/summary', { cache: 'no-store', headers });
    if (!res.ok) return;
    const json = await res.json();
    if (json.status !== 'success' || !json.data) return;

    const d = json.data;
    setText('lpTotalStudents', d.total_students);
    setText('lpStatStudents', d.total_students);
    setText('lpTopbarStudents', d.total_students);
    setText('lpAvgScore', `${d.avg_score}%`);
    setText('lpStatAvgScore', `${d.avg_score}%`);
    setText('lpStatAttendance', `${d.avg_attendance}%`);
    setText('lpPassRate', `${d.pass_rate}%`);
    setText('lpStatPassRate', `${d.pass_rate}%`);
    setText('lpAtRiskCount', d.at_risk_count);
    setText('lpShortageCount', d.shortage_count);

    // Subject averages (anonymized aggregate institutional benchmarks across all 7 courses)
    const ca = d.course_averages || {};
    const chipsContainer = document.getElementById('lpCourseAvgChips');
    if (chipsContainer) {
      const keys = ['DS', 'LDM', 'OOP', 'DBMS', 'DM', 'CTC', 'RAD'];
      chipsContainer.innerHTML = keys
        .filter(k => ca[k] !== undefined)
        .map(k => `<span class="badge bg-light text-dark border font-monospace" style="font-size:0.72rem;">${k}: ${ca[k]}%</span>`)
        .join('');
    }
    setText('lpAvgDS', `${ca.DS || 0}%`);
    setText('lpAvgCOA', `${ca.LDM || ca.COA || 0}%`);
    setText('lpAvgDM', `${ca.DM || 0}%`);

    const auditContainer = document.getElementById('lpRecentAuditList');
    if (auditContainer) {
      const logs = Array.isArray(d.recent_audit) ? d.recent_audit : [];
      if (logs.length === 0) {
        auditContainer.innerHTML = '<div class="small" style="color:#64748b;">No recent gradebook edits yet. Changes saved in Assessments &amp; Attendance appear here with timestamps.</div>';
      } else {
        auditContainer.innerHTML = logs.slice(0, 4).map(l => `
          <div class="d-flex justify-content-between align-items-center py-2 border-bottom small">
            <div><strong>${escapeHtml(l.target)}</strong> &bull; ${escapeHtml(l.detail)}</div>
            <span class="font-monospace" style="color:#64748b; font-size:0.78rem;">${escapeHtml(l.actor)} • ${escapeHtml(l.timestamp)}</span>
          </div>
        `).join('');
      }
    }
  } catch (err) {
    console.warn('Could not hydrate overview telemetry:', err);
  }
}

function setText(id, value) {
  const el = document.getElementById(id);
  if (el && value !== undefined && value !== null) {
    el.textContent = String(value);
  }
}

function escapeHtml(str) {
  return String(str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
