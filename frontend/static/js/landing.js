// ==========================================================================
// ACADPULSE LANDING PAGE — INTERACTIVE BEHAVIORS & LIVE TELEMETRY
// ==========================================================================

document.addEventListener('DOMContentLoaded', () => {
  initStickyHeader();
  initMobileDrawer();
  initScrollReveals();
  hydrateLiveCohortData();
});

function initStickyHeader() {
  const header = document.getElementById('lpHeader');
  if (!header) return;

  const onScroll = () => {
    if (window.scrollY > 24) {
      header.classList.add('is-scrolled');
    } else {
      header.classList.remove('is-scrolled');
    }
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

  drawer.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', closeDrawer);
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
      closeDrawer();
    }
  });
}

function initScrollReveals() {
  const items = document.querySelectorAll('.lp-reveal');
  if (!('IntersectionObserver' in window)) {
    items.forEach((el) => el.classList.add('is-visible'));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );

  items.forEach((el) => observer.observe(el));
}

async function hydrateLiveCohortData() {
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

    // Populate Hero & Telemetry Stats with real backend numbers
    setText('lpTotalStudents', d.total_students);
    setText('lpStatStudents', d.total_students);
    setText('lpTopbarStudents', d.total_students);
    setText('lpAvgScore', `${d.avg_score}%`);
    setText('lpStatAvgScore', `${d.avg_score}%`);
    setText('lpStatAttendance', `${d.avg_attendance}%`);

    const toppers = Array.isArray(d.toppers) ? d.toppers : [];
    if (toppers.length > 0) {
      const top1 = toppers[0];
      setText('lpHeroTopperName', top1.name);
      setText('lpHeroTopperScore', `${top1.composite_score}%`);
    }

    const toppersGrid = document.getElementById('lpToppersGrid');
    if (toppersGrid && toppers.length > 0) {
      toppersGrid.innerHTML = toppers
        .slice(0, 3)
        .map((s, idx) => {
          const rankNum = idx + 1;
          const initial = (s.name || 'S').charAt(0).toUpperCase();
          return `
            <a href="/student-profile?prn=${encodeURIComponent(s.prn)}" class="lp-topper-card text-decoration-none d-block" style="cursor:pointer;">
              <div class="lp-topper-card-head">
                <span class="lp-rank-badge ${rankNum === 1 ? 'is-first' : ''}">RANK #${rankNum}</span>
                <span class="lp-student-prn">Div ${s.division || 'A'}</span>
              </div>
              <div class="lp-student-meta">
                <div class="lp-avatar" aria-hidden="true">${initial}</div>
                <div>
                  <div class="lp-student-name">${escapeHtml(s.name)}</div>
                  <div class="lp-student-prn">PRN ${escapeHtml(s.prn)}</div>
                </div>
              </div>
              <div class="lp-score-row">
                <div>
                  <div class="lp-metric-label">All-3-Subject Avg</div>
                  <div class="lp-score-big">${s.composite_score}%</div>
                </div>
                <span class="lp-sgpa-tag">SGPA ${s.sgpa}</span>
              </div>
            </a>
          `;
        })
        .join('');
    }
  } catch (err) {
    console.warn('Could not hydrate live summary:', err);
  }
}

function setText(id, value) {
  const el = document.getElementById(id);
  if (el && value !== undefined && value !== null) {
    el.textContent = String(value);
  }
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}
