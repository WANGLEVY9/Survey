(() => {
  'use strict';

  const PAGE_SIZE = 12;
  const DOMAIN_COLORS = { ADS: '#0B6E99', UAV: '#D97706', Robotics: '#0D8A72', 'Cross-domain': '#9A4C80' };
  const DOMAIN_EMOJI = { ADS: '🚗', UAV: '🛸', Robotics: '🤖', 'Cross-domain': '🔀' };
  const FIGURES = [
    { name: 'concept-panorama', title: 'Tri-domain closed-loop panorama', desc: 'Multimodal testing inputs → 5 foundation-model families & closed-loop workflow → ADS, UAV & Robotics assurance outputs.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'survey-overview', title: 'Nested model & ecosystem architecture', desc: 'Modality nesting (MLLM ⊃ VLM ⊃ LLM), Diffusion denoising, World rollouts, brand tiles & RQ3 guardrails.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'taxonomy', title: 'Three-lens research taxonomy', desc: 'RQ1 workflow · RQ2 model techniques · RQ3 capabilities, granularity & guardrails with subcategory counts.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'fm-timeline', title: 'FM & UAS testing timeline (2017–2026)', desc: 'Segmented 6-lane co-evolution across 5 foundation-model families and surveyed UAS testing milestones.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'publication-timeline', title: 'Publication velocity & modality shift', desc: 'Annual output by domain + cumulative trajectory + expansion beyond text-only LLMs.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'rq3-reliability', title: 'RQ3 capabilities & testing granularity', desc: 'Manuscript §6.1–6.2 synthesis across 5 fundamental capabilities (n=161) and 3 SUT test levels (n=75).', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'research-landscape', title: 'RQ1 & RQ2 research landscape', desc: 'Domain-stacked distinct study counts vs. total multi-label category assignments.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'domain-rq-matrices', title: 'Domain × RQ coverage matrices', desc: 'Cross-tabulated heatmaps with within-domain penetration percentages.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'model-families', title: 'Foundation model families', desc: 'LLM · VLM · MLLM · Diffusion · World Model distribution stacked by unmanned domain.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'simulator-usage', title: 'Simulation & autopilot stacks', desc: '21 driving simulators, UAV autopilot/SITL stacks & robotics testbeds mentioned across the corpus.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'dataset-usage', title: 'Datasets & failure benchmarks', desc: '8 crash archives, driving perception logs & robotic failure suites mentioned across the corpus.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'citation-landscape', title: 'Bibliometric citation landscape', desc: 'Top-15 cited studies annotated with normalized venues (Semantic Scholar snapshot).', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'research-agenda', title: 'Open challenges & research agenda', desc: '3-column matrix pairing observed evidence gaps with technical pipelines and falsifiable metrics.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
    { name: 'repo-hero', title: 'Repository hero showcase', desc: 'Dark-editorial flagship banner with corpus metrics and closed-loop testing core.', preview: 'png', formats: ['svg', 'png', 'pdf'] },
  ];
  const RQ_COPY = {
    RQ1: { title: 'Testing workflow', text: 'Scenario generation, execution, fault localization and diagnosis, and repair across the testing lifecycle.' },
    RQ2: { title: 'Model techniques', text: 'Prompting, fine-tuning, retrieval, multi-agent collaboration, and other ways to adapt or support large models.' },
    RQ3: { title: 'Reliability', text: 'Hallucination prevention and mitigation, with explicit attention to the validity of testing evidence.' },
  };

  const state = {
    data: null,
    papers: [],
    assignmentsByPaper: new Map(),
    query: '', domain: 'all', rq: 'all', family: 'all', modelFamily: 'all', year: 'all', sort: 'year-desc',
    page: 1,
    filtered: [],
    selected: new Set(),
    savedViews: [],
    lastDialogTrigger: null,
    toastTimer: null,
  };

  const el = {};

  document.addEventListener('DOMContentLoaded', () => {
    cacheElements();
    bindEvents();
    syncThemeButton();
    loadCatalog();
  });

  function cacheElements() {
    const ids = [
      'global-search', 'search-shortcut', 'theme-toggle', 'menu-button', 'sidebar', 'sidebar-scrim',
      'suggest-button', 'loading-bar', 'error-panel', 'error-message', 'retry-button', 'app-content',
      'metric-studies', 'metric-assignments', 'metric-years', 'metric-snapshot', 'metric-sparkline',
      'trend-chart', 'trend-total', 'domain-bars', 'rq-list', 'nav-paper-count', 'sidebar-snapshot',
      'domain-filter', 'rq-filter', 'family-filter', 'model-family-filter', 'year-filter', 'sort-filter', 'reset-filters',
      'results-count', 'active-filter-note', 'paper-list', 'empty-state', 'empty-reset', 'pagination',
      'saved-views', 'selection-bar', 'selection-count', 'export-selected', 'clear-selection', 'select-all', 'save-view',
      'figure-list', 'figure-dialog', 'figure-title', 'figure-desc', 'figure-preview', 'fig-dl-svg', 'fig-dl-png', 'fig-dl-pdf', 'fig-copy', 'figure-close',
      'export-filtered', 'provenance-snapshot', 'provenance-commit', 'paper-dialog', 'dialog-close',
      'dialog-content', 'dialog-id', 'toast',
    ];
    ids.forEach(id => { el[id] = document.getElementById(id); });
  }

  function bindEvents() {
    el['global-search'].addEventListener('input', event => {
      state.query = event.target.value.trim();
      state.page = 1;
      renderPapers();
      syncUrl();
    });
    el['global-search'].addEventListener('keydown', event => {
      if (event.key === 'Enter') {
        event.preventDefault();
        document.getElementById('papers').scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth' });
      }
    });
    document.addEventListener('keydown', event => {
      const target = event.target;
      const editing = target instanceof HTMLInputElement || target instanceof HTMLTextAreaElement || target instanceof HTMLSelectElement || target.isContentEditable;
      if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
        event.preventDefault();
        el['global-search'].focus();
        el['global-search'].select();
      } else if (event.key === '/' && !editing && !el['paper-dialog'].open) {
        event.preventDefault();
        el['global-search'].focus();
      }
    });

    const filterMap = { 'domain-filter': 'domain', 'rq-filter': 'rq', 'family-filter': 'family', 'model-family-filter': 'modelFamily', 'year-filter': 'year', 'sort-filter': 'sort' };
    Object.entries(filterMap).forEach(([id, key]) => {
      el[id].addEventListener('change', event => {
        state[key] = event.target.value;
        state.page = 1;
        renderPapers();
        syncUrl();
      });
    });
    el['reset-filters'].addEventListener('click', resetFilters);
    el['empty-reset'].addEventListener('click', resetFilters);
    el['save-view'].addEventListener('click', saveView);
    el['export-selected'].addEventListener('click', exportSelected);
    el['clear-selection'].addEventListener('click', () => { state.selected.clear(); updateSelectionUI(); showToast('Selection cleared'); });
    el['select-all'].addEventListener('change', event => {
      const pageIds = state.filtered.slice((state.page - 1) * PAGE_SIZE, state.page * PAGE_SIZE).map(paper => paper.id);
      if (event.target.checked) pageIds.forEach(id => state.selected.add(id));
      else pageIds.forEach(id => state.selected.delete(id));
      updateSelectionUI();
      renderPapers({ preservePage: true });
    });
    el['paper-list'].addEventListener('change', event => {
      const box = event.target.closest('[data-select-id]');
      if (!box) return;
      if (box.checked) state.selected.add(box.dataset.selectId);
      else state.selected.delete(box.dataset.selectId);
      updateSelectionUI();
    });
    el['saved-views'].addEventListener('click', event => {
      const del = event.target.closest('[data-delete-view]');
      if (del) { deleteView(del.dataset.deleteView); return; }
      const chip = event.target.closest('[data-apply-view]');
      if (chip) applyView(chip.dataset.applyView);
    });
    el['retry-button'].addEventListener('click', loadCatalog);
    el['export-filtered'].addEventListener('click', exportFilteredCsv);
    el['theme-toggle'].addEventListener('click', toggleTheme);
    el['menu-button'].addEventListener('click', () => setSidebar(!el.sidebar.classList.contains('open')));
    el['sidebar-scrim'].addEventListener('click', () => setSidebar(false));
    document.querySelectorAll('.nav-item, .brand').forEach(link => link.addEventListener('click', () => setSidebar(false)));
    document.querySelectorAll('[data-showcase-src]').forEach(tab => tab.addEventListener('click', () => {
      const img = document.getElementById('showcase-img');
      if (!img) return;
      img.src = tab.dataset.showcaseSrc;
      img.alt = tab.dataset.showcaseAlt || '';
      document.querySelectorAll('.showcase-tab').forEach(btn => btn.classList.toggle('active', btn === tab));
    }));
    el['suggest-button'].addEventListener('click', () => window.open('https://github.com/WANGLEVY9/Survey/issues/new?template=new-paper.yml', '_blank', 'noopener,noreferrer'));
    el['paper-list'].addEventListener('click', event => {
      const button = event.target.closest('[data-paper-id]');
      if (button) openPaper(button.dataset.paperId, button);
    });
    el['pagination'].addEventListener('click', event => {
      const button = event.target.closest('[data-page]');
      if (!button || button.disabled) return;
      state.page = Number(button.dataset.page);
      renderPapers({ preservePage: true });
      syncUrl();
      document.getElementById('results-count').scrollIntoView({ block: 'start', behavior: reducedMotion() ? 'auto' : 'smooth' });
    });
    el['figure-list'].addEventListener('click', event => {
      const button = event.target.closest('[data-figure]');
      if (button) openFigure(button.dataset.figure, button);
    });
    el['figure-close'].addEventListener('click', () => el['figure-dialog'].close());
    el['figure-dialog'].addEventListener('click', event => { if (event.target === el['figure-dialog']) el['figure-dialog'].close(); });
    el['fig-copy'].addEventListener('click', copyFigureSvg);
    el['dialog-close'].addEventListener('click', () => el['paper-dialog'].close());
    el['paper-dialog'].addEventListener('click', event => {
      if (event.target === el['paper-dialog']) el['paper-dialog'].close();
      const copyButton = event.target.closest('[data-copy-key]');
      if (copyButton) copyText(copyButton.dataset.copyKey);
    });
    el['paper-dialog'].addEventListener('close', () => {
      if (state.lastDialogTrigger) state.lastDialogTrigger.focus();
    });
    el['figure-dialog'].addEventListener('close', () => {
      if (state.lastFigureTrigger) state.lastFigureTrigger.focus();
    });
    if ('IntersectionObserver' in window) observeSections();
    if (!/Mac|iPhone|iPad/.test(navigator.platform)) el['search-shortcut'].textContent = 'Ctrl K';
  }

  async function loadCatalog() {
    el['error-panel'].hidden = true;
    el['app-content'].setAttribute('aria-busy', 'true');
    el['paper-list'].setAttribute('aria-busy', 'true');
    el['app-content'].classList.add('is-loading');
    const loadingTimer = window.setTimeout(() => { el['loading-bar'].hidden = false; }, 200);
    const controller = new AbortController();
    const timeout = window.setTimeout(() => controller.abort(), 12000);
    try {
      const response = await fetch('data/catalog.json', { cache: 'no-store', signal: controller.signal });
      if (!response.ok) throw new Error(`Catalog request returned HTTP ${response.status}.`);
      const data = await response.json();
      if (!data || !Array.isArray(data.papers) || !Array.isArray(data.assignments)) throw new Error('The catalog response has an invalid structure.');
      initializeData(data);
      renderAll();
      setupReveal();
      setupParallax();
    } catch (error) {
      console.error(error);
      const offline = navigator.onLine === false;
      el['error-message'].textContent = offline
        ? 'You appear to be offline. Reconnect, then retry. Any previously loaded data remains available.'
        : `${error.name === 'AbortError' ? 'The request timed out.' : error.message} Retry, or serve the docs directory through a local HTTP server.`;
      el['error-panel'].hidden = false;
      if (!state.data) el['paper-list'].innerHTML = '';
    } finally {
      clearTimeout(loadingTimer);
      clearTimeout(timeout);
      el['loading-bar'].hidden = true;
      el['app-content'].classList.remove('is-loading');
      el['app-content'].setAttribute('aria-busy', 'false');
      el['paper-list'].setAttribute('aria-busy', 'false');
    }
  }

  function initializeData(data) {
    state.data = data;
    state.papers = data.papers;
    state.assignmentsByPaper = new Map(data.papers.map(paper => [paper.id, []]));
    data.assignments.forEach(item => {
      if (!state.assignmentsByPaper.has(item.paper_id)) state.assignmentsByPaper.set(item.paper_id, []);
      state.assignmentsByPaper.get(item.paper_id).push(item);
    });
    populateFilters();
    restoreFiltersFromUrl();
    loadSavedViews();
  }

  function renderAll() {
    const { summary } = state.data;
    el['metric-studies'].textContent = summary.studies.toLocaleString();
    el['metric-assignments'].textContent = summary.assignments.toLocaleString();
    const years = Object.keys(summary.years).map(Number).sort((a, b) => a - b);
    el['metric-years'].textContent = `${years[0]}–${years.at(-1)}`;
    el['metric-snapshot'].textContent = `Snapshot ${summary.snapshot}`;
    el['sidebar-snapshot'].textContent = summary.snapshot;
    el['nav-paper-count'].textContent = summary.studies;
    el['trend-total'].textContent = `${summary.studies} studies total`;
    el['provenance-snapshot'].textContent = summary.snapshot;
    el['provenance-commit'].textContent = `Overleaf Git ${summary.source_commit}`;
    renderTrendChart();
    renderSparkline();
    renderDomainBars();
    renderRqList();
    renderFigures();
    renderPapers();
    loadResources();
  }

  function setupParallax() {
    const img = document.getElementById('showcase-img');
    if (!img) return;
    const update = () => {
      if (reducedMotion()) { img.style.setProperty('--py', '0px'); return; }
      const rect = img.getBoundingClientRect();
      const center = window.innerHeight / 2;
      const delta = (rect.top + rect.height / 2 - center) / window.innerHeight;
      img.style.setProperty('--py', `${(-delta * 26).toFixed(2)}px`);
    };
    update();
    window.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
  }

  function setupReveal() {
    const targets = document.querySelectorAll('.panel, .metric-primary, .metric-secondary, .rq-row, .figure-list figure, .download-item');
    if (!('IntersectionObserver' in window)) { targets.forEach(node => node.classList.add('in')); return; }
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) { entry.target.classList.add('in'); observer.unobserve(entry.target); }
      });
    }, { threshold: 0.12 });
    targets.forEach(node => { node.classList.add('reveal'); observer.observe(node); });
  }

  function renderFigures() {
    el['figure-list'].innerHTML = FIGURES.map((figure, index) => `
      <figure class="${index === 0 ? 'feature-figure' : ''}">
        <button class="figure-open" data-figure="${figure.name}" aria-label="Expand ${escapeAttr(figure.title)} at full scale">
          <img src="assets/figures/${figure.name}.${figure.preview}" alt="${escapeAttr(figure.desc)}" loading="lazy">
        </button>
        <figcaption><div><strong>${escapeHtml(figure.title)}</strong><span>${escapeHtml(figure.desc)}</span></div><span class="figure-formats">${figure.formats.join(' · ').toUpperCase()}</span></figcaption>
      </figure>`).join('');
  }

  function openFigure(name, trigger) {
    const figure = FIGURES.find(item => item.name === name);
    if (!figure) return;
    state.currentFigure = figure;
    state.lastFigureTrigger = trigger;
    el['figure-title'].textContent = figure.title;
    el['figure-desc'].textContent = figure.desc;
    el['figure-preview'].src = `assets/figures/${figure.name}.svg`;
    el['figure-preview'].alt = figure.desc;
    el['fig-dl-svg'].href = `assets/figures/${figure.name}.svg`;
    el['fig-dl-png'].href = `assets/figures/${figure.name}.png`;
    el['fig-dl-pdf'].href = `assets/figures/${figure.name}.pdf`;
    el['fig-dl-pdf'].hidden = !figure.formats.includes('pdf');
    el['figure-dialog'].showModal();
    el['figure-close'].focus();
  }

  async function copyFigureSvg() {
    if (!state.currentFigure) return;
    try {
      const response = await fetch(`assets/figures/${state.currentFigure.name}.svg`, { cache: 'no-store' });
      const text = await response.text();
      await navigator.clipboard.writeText(text);
      showToast('SVG markup copied');
    } catch (_) {
      showToast('Copy unavailable; use Download SVG');
    }
  }

  async function loadResources() {
    const panel = document.getElementById('resources-panel');
    if (!panel) return;
    try {
      const response = await fetch('data/resources.json', { cache: 'no-store' });
      if (!response.ok) throw new Error('resources request failed');
      renderResources(await response.json(), panel);
    } catch (_) {
      panel.innerHTML = '<h3>Platforms & datasets</h3><p class="source-note">Resource usage data is unavailable in this view. Download resources.json from the data section.</p>';
    }
  }

  function renderResources(resources, panel) {
    const sim = resources.simulators.filter(row => row.usage > 0).slice(0, 6);
    const data = resources.datasets.filter(row => row.usage > 0).slice(0, 6);
    const max = Math.max(1, ...sim.map(row => row.usage), ...data.map(row => row.usage));
    const bar = row => `<div class="domain-row"><div class="domain-row-heading"><strong>${escapeHtml(row.name)}</strong><span>${row.usage}</span></div><div class="domain-track"><div class="domain-fill" style="width:${row.usage / max * 100}%;background:var(--accent)"></div></div></div>`;
    panel.innerHTML = `<div class="panel-heading"><div><span class="panel-eyebrow">Corpus-grounded</span><h2>Platforms & datasets</h2></div></div>
      <p class="source-note">Title/abstract mentions (lower bounds).</p>
      <h3 class="resources-subhead">Simulators</h3><div class="domain-bars">${sim.map(bar).join('') || '<p class="source-note">No mentions recorded.</p>'}</div>
      <h3 class="resources-subhead">Datasets</h3><div class="domain-bars">${data.map(bar).join('') || '<p class="source-note">No mentions recorded.</p>'}</div>`;
  }

  function populateFilters() {
    const yearValues = [...new Set(state.papers.map(paper => paper.year))].sort((a, b) => b - a);
    el['year-filter'].innerHTML = '<option value="all">All years</option>' + yearValues.map(year => `<option value="${year}">${year}</option>`).join('');
    const groups = Object.entries(state.data.taxonomy).map(([rq, titles]) => {
      const options = titles.map(title => `<option value="${escapeAttr(title)}">${escapeHtml(title)}</option>`).join('');
      return `<optgroup label="${escapeAttr(rq)}">${options}</optgroup>`;
    }).join('');
    el['family-filter'].innerHTML = '<option value="all">All families</option>' + groups;
    const modelFamilies = [...new Set(state.papers.flatMap(paper => paper.model_families || []))].sort();
    el['model-family-filter'].innerHTML = '<option value="all">All model families</option>' + modelFamilies.map(family => `<option value="${escapeAttr(family)}">${escapeHtml(family)}</option>`).join('');
  }

  function restoreFiltersFromUrl() {
    const params = new URLSearchParams(window.location.search);
    const allowed = {
      domain: new Set(['all', 'ADS', 'UAV', 'Robotics', 'Cross-domain']),
      rq: new Set(['all', 'RQ1', 'RQ2', 'RQ3']),
      year: new Set(['all', ...[...el['year-filter'].options].map(option => option.value)]),
      family: new Set(['all', ...[...el['family-filter'].options].map(option => option.value)]),
      modelFamily: new Set(['all', ...[...el['model-family-filter'].options].map(option => option.value)]),
      sort: new Set(['year-desc', 'year-asc', 'title', 'citation', 'citations']),
    };
    ['domain', 'rq', 'year', 'family', 'modelFamily', 'sort'].forEach(key => {
      const value = params.get(key);
      if (value && allowed[key].has(value)) state[key] = value;
    });
    state.query = (params.get('q') || '').trim();
    state.page = Math.max(1, Number(params.get('page')) || 1);
    el['global-search'].value = state.query;
    el['domain-filter'].value = state.domain;
    el['rq-filter'].value = state.rq;
    el['family-filter'].value = state.family;
    el['model-family-filter'].value = state.modelFamily;
    el['year-filter'].value = state.year;
    el['sort-filter'].value = state.sort;
  }

  function renderTrendChart() {
    const yearCounts = Object.entries(state.data.summary.years).map(([year, count]) => ({ year: Number(year), count })).sort((a, b) => a.year - b.year);
    const width = 680, height = 240, left = 36, right = 22, top = 28, bottom = 36;
    const chartWidth = width - left - right, chartHeight = height - top - bottom;
    const max = Math.max(...yearCounts.map(item => item.count), 1);
    const niceMax = Math.ceil(max / 20) * 20 || max;
    const x = index => left + (yearCounts.length === 1 ? chartWidth / 2 : index * chartWidth / (yearCounts.length - 1));
    const y = value => top + chartHeight - value / niceMax * chartHeight;
    const points = yearCounts.map((item, index) => [x(index), y(item.count)]);
    const line = points.map((point, index) => `${index ? 'L' : 'M'}${point[0].toFixed(1)},${point[1].toFixed(1)}`).join(' ');
    const area = `${line} L${points.at(-1)[0].toFixed(1)},${(top + chartHeight).toFixed(1)} L${points[0][0].toFixed(1)},${(top + chartHeight).toFixed(1)} Z`;
    const gridValues = [0, Math.round(niceMax / 2), niceMax];
    const grid = gridValues.map(value => `<g><line class="chart-grid" x1="${left}" x2="${width - right}" y1="${y(value)}" y2="${y(value)}"/><text class="chart-axis-text" x="${left - 8}" y="${y(value) + 4}" text-anchor="end">${value}</text></g>`).join('');
    const nodes = yearCounts.map((item, index) => {
      const [px, py] = points[index];
      return `<g><circle cx="${px}" cy="${py}" r="4.5" fill="var(--surface)" stroke="var(--accent)" stroke-width="2.5"/><text class="chart-value" x="${px}" y="${py - 12}" text-anchor="middle">${item.count}</text><text class="chart-axis-text" x="${px}" y="${height - 10}" text-anchor="middle">${item.year}</text></g>`;
    }).join('');
    el['trend-chart'].innerHTML = `<svg viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="trend-title trend-desc"><title id="trend-title">Annual curated study counts</title><desc id="trend-desc">${yearCounts.map(item => `${item.year}: ${item.count} studies`).join('; ')}. The final year is a snapshot.</desc><path d="${area}" fill="var(--accent)" opacity=".10"/><path d="${line}" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>${grid}${nodes}</svg>`;
    el['trend-chart'].setAttribute('aria-label', yearCounts.map(item => `${item.year}: ${item.count}`).join(', '));
  }

  function renderSparkline() {
    const counts = Object.entries(state.data.summary.years).sort((a, b) => Number(a[0]) - Number(b[0])).map(entry => entry[1]);
    const max = Math.max(...counts, 1);
    const points = counts.map((count, index) => [8 + index * 144 / Math.max(counts.length - 1, 1), 45 - count / max * 34]);
    const path = points.map((point, index) => `${index ? 'L' : 'M'}${point[0].toFixed(1)},${point[1].toFixed(1)}`).join(' ');
    const area = `${path} L${points.at(-1)[0]},49 L${points[0][0]},49 Z`;
    el['metric-sparkline'].innerHTML = `<path d="${area}" fill="var(--accent)" opacity=".13"/><path d="${path}" fill="none" stroke="var(--accent)" stroke-width="2.5" stroke-linecap="round"/>${points.map(point => `<circle cx="${point[0]}" cy="${point[1]}" r="3" fill="var(--accent)"/>`).join('')}`;
  }

  function renderDomainBars() {
    const { domains } = state.data.summary;
    const labels = state.data.domain_labels;
    const max = Math.max(...Object.values(domains), 1);
    el['domain-bars'].innerHTML = ['ADS', 'UAV', 'Robotics', 'Cross-domain'].map(domain => {
      const count = domains[domain] || 0;
      const percentage = count / state.data.summary.studies * 100;
      return `<div class="domain-row"><div class="domain-row-heading"><strong>${escapeHtml(labels[domain] || domain)}</strong><span>${count} · ${percentage.toFixed(1)}%</span></div><div class="domain-track" aria-hidden="true"><div class="domain-fill" style="width:${count / max * 100}%;background:${DOMAIN_COLORS[domain]}"></div></div></div>`;
    }).join('');
  }

  function renderRqList() {
    const { summary } = state.data;
    el['rq-list'].innerHTML = ['RQ1', 'RQ2', 'RQ3'].map(rq => {
      const families = summary.tables.filter(item => item.rq === rq).length;
      return `<a class="rq-row" href="#papers" data-rq-link="${rq}"><span class="rq-number">${rq}</span><h3>${RQ_COPY[rq].title}</h3><p>${RQ_COPY[rq].text}</p><span class="rq-metric"><strong>${summary.rqs[rq] || 0}</strong>studies · ${families} ${families === 1 ? 'family' : 'families'}</span></a>`;
    }).join('');
    document.querySelectorAll('[data-rq-link]').forEach(link => link.addEventListener('click', () => {
      state.rq = link.dataset.rqLink;
      el['rq-filter'].value = state.rq;
      state.page = 1;
      renderPapers();
      syncUrl();
    }));
  }

  function renderPapers(options = {}) {
    if (!state.data) return;
    if (!options.preservePage) {
      const maxPage = Math.max(1, Math.ceil(computeFiltered().length / PAGE_SIZE));
      if (state.page > maxPage) state.page = 1;
    }
    const filtered = computeFiltered();
    state.filtered = filtered;
    const totalPages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
    state.page = Math.min(Math.max(1, state.page), totalPages);
    const start = (state.page - 1) * PAGE_SIZE;
    const visible = filtered.slice(start, start + PAGE_SIZE);
    el['results-count'].textContent = `${filtered.length.toLocaleString()} ${filtered.length === 1 ? 'study' : 'studies'} · page ${state.page} of ${totalPages}`;
    const activeCount = [state.domain, state.rq, state.family, state.modelFamily, state.year].filter(value => value !== 'all').length + (state.query ? 1 : 0);
    el['active-filter-note'].textContent = activeCount ? `${activeCount} active ${activeCount === 1 ? 'filter' : 'filters'}` : 'Canonical catalog';
    el['paper-list'].innerHTML = visible.map(paperRow).join('');
    el['empty-state'].hidden = filtered.length !== 0;
    el['paper-list'].hidden = filtered.length === 0;
    el['export-filtered'].disabled = filtered.length === 0;
    renderPagination(totalPages);
    updateSelectionUI();
  }

  function loadSavedViews() {
    try { state.savedViews = JSON.parse(localStorage.getItem('uas-saved-views') || '[]'); }
    catch (_) { state.savedViews = []; }
    renderSavedViews();
  }

  function persistViews() {
    try { localStorage.setItem('uas-saved-views', JSON.stringify(state.savedViews)); } catch (_) { /* views stay in memory */ }
  }

  function viewName() {
    const parts = [];
    if (state.query) parts.push(`“${state.query}”`);
    if (state.domain !== 'all') parts.push(state.domain);
    if (state.rq !== 'all') parts.push(state.rq);
    if (state.family !== 'all') parts.push(state.family);
    if (state.modelFamily !== 'all') parts.push(state.modelFamily);
    if (state.year !== 'all') parts.push(state.year);
    return parts.length ? parts.join(' · ') : 'All studies';
  }

  function renderSavedViews() {
    const host = el['saved-views'];
    if (!state.savedViews.length) {
      host.innerHTML = '<span class="saved-hint">💾 Save the current filter combination as a reusable view.</span>';
      return;
    }
    host.innerHTML = state.savedViews.map(view =>
      `<span class="view-chip"><button class="view-apply" data-apply-view="${escapeAttr(view.id)}" title="Apply view">${escapeHtml(view.name)}</button><button class="view-delete" data-delete-view="${escapeAttr(view.id)}" aria-label="Delete view ${escapeAttr(view.name)}">×</button></span>`
    ).join('');
  }

  function saveView() {
    const view = {
      id: 'v' + Date.now().toString(36),
      name: `${viewName()} (${computeFiltered().length})`,
      filters: { query: state.query, domain: state.domain, rq: state.rq, family: state.family, modelFamily: state.modelFamily, year: state.year, sort: state.sort },
    };
    state.savedViews.push(view);
    persistViews();
    renderSavedViews();
    showToast('View saved');
  }

  function applyView(id) {
    const view = state.savedViews.find(item => item.id === id);
    if (!view) return;
    Object.assign(state, view.filters, { page: 1 });
    el['global-search'].value = state.query;
    el['domain-filter'].value = state.domain;
    el['rq-filter'].value = state.rq;
    el['family-filter'].value = state.family;
    el['model-family-filter'].value = state.modelFamily;
    el['year-filter'].value = state.year;
    el['sort-filter'].value = state.sort;
    renderPapers();
    syncUrl();
    showToast(`Applied “${view.name}”`);
  }

  function deleteView(id) {
    const index = state.savedViews.findIndex(item => item.id === id);
    if (index < 0) return;
    const [removed] = state.savedViews.splice(index, 1);
    persistViews();
    renderSavedViews();
    showToast('View deleted', 'Undo', () => {
      state.savedViews.splice(Math.min(index, state.savedViews.length), 0, removed);
      persistViews();
      renderSavedViews();
    });
  }

  function updateSelectionUI() {
    const count = state.selected.size;
    el['selection-bar'].hidden = count === 0;
    el['selection-count'].textContent = `${count} selected`;
    const pageIds = state.filtered.slice((state.page - 1) * PAGE_SIZE, state.page * PAGE_SIZE).map(paper => paper.id);
    el['select-all'].checked = pageIds.length > 0 && pageIds.every(id => state.selected.has(id));
  }

  function exportSelected() {
    const rows = state.papers.filter(paper => state.selected.has(paper.id));
    if (!rows.length) return;
    const fields = ['id', 'title', 'year', 'domain', 'venue', 'authors', 'doi', 'arxiv', 'url', 'rqs', 'citation_count'];
    const csv = [fields, ...rows.map(paper => fields.map(field => paper[field] ?? ''))].map(row => row.map(csvCell).join(',')).join('\r\n');
    downloadBlob(new Blob(['﻿', csv], { type: 'text/csv;charset=utf-8' }), `uas-survey-selected-${rows.length}.csv`);
    showToast(`Exported ${rows.length} selected studies`);
  }

  function computeFiltered() {
    const tokens = normalize(state.query).split(/\s+/).filter(Boolean);
    const result = state.papers.filter(paper => {
      if (state.domain !== 'all') {
        const inDomain = state.domain === 'Cross-domain' ? paper.domain === 'Cross-domain' : paper.domains.includes(state.domain);
        if (!inDomain) return false;
      }
      if (state.rq !== 'all' && !paper.rqs.includes(state.rq)) return false;
      if (state.year !== 'all' && String(paper.year) !== state.year) return false;
      const assignments = state.assignmentsByPaper.get(paper.id) || [];
      if (state.family !== 'all' && !assignments.some(item => item.table_title === state.family)) return false;
      if (state.modelFamily !== 'all' && !(paper.model_families || []).includes(state.modelFamily)) return false;
      if (tokens.length) {
        const haystack = normalize([
          paper.title, paper.venue, paper.venue_short, paper.doi, paper.arxiv, paper.citation_key,
          paper.abstract || '', ...(paper.model_families || []), ...(paper.models || []).map(model => model.name),
          ...(paper.authors || []), ...assignments.map(item => `${item.table_title} ${item.category}`),
        ].join(' '));
        if (!tokens.every(token => haystack.includes(token))) return false;
      }
      return true;
    });
    return result.sort((a, b) => {
      if (state.sort === 'title') return a.title.localeCompare(b.title);
      if (state.sort === 'citation') return (a.citation_number ?? Infinity) - (b.citation_number ?? Infinity) || a.title.localeCompare(b.title);
      if (state.sort === 'citations') return (b.citation_count ?? -1) - (a.citation_count ?? -1) || a.title.localeCompare(b.title);
      const direction = state.sort === 'year-asc' ? 1 : -1;
      return direction * (a.year - b.year) || a.title.localeCompare(b.title);
    });
  }

  function paperRow(paper) {
    const authors = paper.authors || [];
    const authorText = authors.length > 2 ? `${authors[0]} et al.` : authors.join(' & ') || 'Authors not recorded';
    const metaBits = [];
    if (paper.citation_count != null) metaBits.push(`📈 ${paper.citation_count} citations`);
    const modelText = (paper.models || []).map(m => m.name).join(', ') || (paper.model_families || []).join(', ');
    if (modelText) metaBits.push(`🧠 ${modelText}`);
    if (paper.hardware) metaBits.push(`💻 ${paper.hardware}`);
    const metaLine = metaBits.length ? `<span class="paper-meta">${escapeHtml(metaBits.join('  ·  '))}</span>` : '';
    const checked = state.selected.has(paper.id) ? 'checked' : '';
    return `<article class="paper-row">
      <label class="row-select"><input type="checkbox" data-select-id="${escapeAttr(paper.id)}" ${checked} aria-label="Select ${escapeAttr(paper.title)}"><span aria-hidden="true"></span></label>
      <div><button class="paper-title-button" data-paper-id="${escapeAttr(paper.id)}" aria-label="Open details for ${escapeAttr(paper.title)}"><strong>${escapeHtml(paper.title)}</strong></button><span class="paper-byline">${escapeHtml(authorText)} · ${escapeHtml(paper.venue_short)} · ${paper.year}</span>${metaLine}</div>
      <span class="paper-domain"><span class="domain-emoji" aria-hidden="true">${DOMAIN_EMOJI[paper.domain] || '🔀'}</span><span class="domain-marker" style="--domain-color:${DOMAIN_COLORS[paper.domain] || '#73827f'}"></span>${escapeHtml(shortDomain(paper.domain))}</span>
      <span class="paper-rqs">${paper.rqs.map(rq => `<span class="rq-tag">${rq}</span>`).join('')}</span>
      <button class="paper-open" data-paper-id="${escapeAttr(paper.id)}" aria-label="View ${escapeAttr(paper.id)} details"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button>
    </article>`;
  }

  function renderPagination(totalPages) {
    if (totalPages <= 1) {
      el['pagination'].innerHTML = '';
      return;
    }
    const candidates = new Set([1, totalPages, state.page - 1, state.page, state.page + 1]);
    const pages = [...candidates].filter(page => page >= 1 && page <= totalPages).sort((a, b) => a - b);
    let previous = 0;
    const buttons = [];
    pages.forEach(page => {
      if (previous && page - previous > 1) buttons.push('<span class="page-status">…</span>');
      buttons.push(`<button class="page-button ${page === state.page ? 'active' : ''}" data-page="${page}" ${page === state.page ? 'aria-current="page"' : ''} aria-label="Page ${page}">${page}</button>`);
      previous = page;
    });
    el['pagination'].innerHTML = `<button class="page-button" data-page="${state.page - 1}" ${state.page === 1 ? 'disabled' : ''}>Previous</button>${buttons.join('')}<button class="page-button" data-page="${state.page + 1}" ${state.page === totalPages ? 'disabled' : ''}>Next</button>`;
  }

  function openPaper(paperId, trigger) {
    const paper = state.papers.find(item => item.id === paperId);
    if (!paper) return;
    state.lastDialogTrigger = trigger;
    el['dialog-id'].textContent = `${paper.id} · ${paper.citation_key}`;
    const assignments = state.assignmentsByPaper.get(paper.id) || [];
    const groups = new Map();
    assignments.forEach(item => {
      const key = `${item.rq}|${item.table_title}`;
      if (!groups.has(key)) groups.set(key, { rq: item.rq, title: item.table_title, items: [] });
      groups.get(key).items.push(item);
    });
    const groupHtml = [...groups.values()].map(group => {
      const seen = new Set();
      const items = group.items.filter(item => {
        const key = `${item.category}|${item.domain}`;
        if (seen.has(key)) return false;
        seen.add(key);
        return true;
      });
      return `<div class="assignment-group"><strong>${escapeHtml(group.rq)} · ${escapeHtml(group.title)}</strong><ul>${items.map(item => `<li><span class="assignment-domain">${escapeHtml(item.domain)}</span> · ${escapeHtml(item.category_path.join(' → '))}</li>`).join('')}</ul></div>`;
    }).join('');
    const doiLink = paper.doi ? `<a href="${safeUrl(`https://doi.org/${paper.doi}`)}" target="_blank" rel="noopener noreferrer">${escapeHtml(paper.doi)}</a>` : 'Not recorded';
    const modelNames = (paper.models || []).map(model => model.name);
    const modelFamilies = paper.model_families || [];
    const modelText = modelNames.length ? modelNames.join(', ') : (modelFamilies.length ? modelFamilies.join(', ') : 'Not recorded');
    const modelNote = modelNames.length ? 'Model names are title/abstract mentions, not a verified list of used models.' : (modelFamilies.length ? 'Model families are inferred from title/abstract or reference mapping.' : '');
    const abstractHtml = paper.abstract ? `<section class="dialog-section"><h3>Abstract</h3><p class="dialog-abstract">${escapeHtml(paper.abstract)}</p><p class="source-note">Source: ${escapeHtml(paper.abstract_source || 'public metadata')}.</p></section>` : '';
    const citationText = paper.citation_count != null ? `${paper.citation_count} (${escapeHtml(paper.citation_source || 'public metadata')}, checked ${escapeHtml(paper.citation_checked_at || 'unrecorded')})` : 'Not recorded';
    el['dialog-content'].innerHTML = `<h2 class="dialog-title" id="dialog-title">${escapeHtml(paper.title)}</h2>
      <p class="dialog-authors">${escapeHtml((paper.authors || []).join(', ') || 'Authors not recorded')}</p>
      <div class="dialog-meta"><span>${escapeHtml(paper.publication_date || paper.year)}</span><span>${escapeHtml(paper.venue_short)}</span><span>${escapeHtml(shortDomain(paper.domain))}</span>${paper.rqs.map(rq => `<span>${rq}</span>`).join('')}</div>
      <div class="dialog-actions"><a class="primary-button" href="${safeUrl(paper.url)}" target="_blank" rel="noopener noreferrer">Open article</a>${paper.pdf_url ? `<a class="secondary-button" href="${safeUrl(paper.pdf_url)}" target="_blank" rel="noopener noreferrer">Open PDF</a>` : ''}${paper.code_url ? `<a class="secondary-button" href="${safeUrl(paper.code_url)}" target="_blank" rel="noopener noreferrer">Code</a>` : ''}${paper.project_url ? `<a class="secondary-button" href="${safeUrl(paper.project_url)}" target="_blank" rel="noopener noreferrer">Project</a>` : ''}<button class="secondary-button" data-copy-key="${escapeAttr(paper.citation_key)}">Copy citation key</button></div>
      ${abstractHtml}
      <section class="dialog-section"><h3>Models & citation impact</h3><dl class="identifier-list"><div><dt>Models / family</dt><dd>${escapeHtml(modelText)}</dd></div><div><dt>Citations</dt><dd>${citationText}</dd></div>${paper.hardware ? `<div><dt>Hardware</dt><dd>${escapeHtml(paper.hardware)}</dd></div>` : ''}</dl>${modelNote ? `<p class="source-note">${escapeHtml(modelNote)}</p>` : ''}</section>
      <section class="dialog-section"><h3>Curated classification paths</h3>${groupHtml || '<p class="source-note">No classification assignments recorded.</p>'}</section>
      <section class="dialog-section"><h3>Identifiers & provenance</h3><dl class="identifier-list"><div><dt>DOI</dt><dd>${doiLink}</dd></div><div><dt>arXiv</dt><dd>${paper.arxiv ? `<a href="${safeUrl(`https://arxiv.org/abs/${paper.arxiv}`)}" target="_blank" rel="noopener noreferrer">${escapeHtml(paper.arxiv)}</a>` : 'Not recorded'}</dd></div><div><dt>Citation number</dt><dd>${paper.citation_number ?? 'Not recorded'}</dd></div><div><dt>Source lines</dt><dd>${(paper.source_lines || []).join(', ') || 'Not recorded'}</dd></div><div><dt>Access audit</dt><dd>${escapeHtml(paper.access_status || 'Not recorded')}</dd></div>${paper.note ? `<div><dt>Record note</dt><dd>${escapeHtml(paper.note)}</dd></div>` : ''}</dl><p class="source-note">Classification is multi-label. Empty identifiers are intentionally left unrecorded rather than inferred.</p></section>`;
    el['paper-dialog'].showModal();
    el['dialog-close'].focus();
  }

  function exportFilteredCsv() {
    if (!state.filtered.length) return;
    const fields = ['id', 'title', 'year', 'domain', 'venue', 'authors', 'doi', 'arxiv', 'url', 'rqs'];
    const rows = state.filtered.map(paper => [
      paper.id, paper.title, paper.year, paper.domain, paper.venue,
      (paper.authors || []).join('; '), paper.doi, paper.arxiv, paper.url, paper.rqs.join('; '),
    ]);
    const csv = [fields, ...rows].map(row => row.map(csvCell).join(',')).join('\r\n');
    downloadBlob(new Blob(['﻿', csv], { type: 'text/csv;charset=utf-8' }), `uas-survey-${state.filtered.length}-studies.csv`);
    showToast(`Exported ${state.filtered.length} filtered studies`);
  }

  function resetFilters() {
    Object.assign(state, { query: '', domain: 'all', rq: 'all', family: 'all', modelFamily: 'all', year: 'all', sort: 'year-desc', page: 1 });
    el['global-search'].value = '';
    el['domain-filter'].value = 'all';
    el['rq-filter'].value = 'all';
    el['family-filter'].value = 'all';
    el['model-family-filter'].value = 'all';
    el['year-filter'].value = 'all';
    el['sort-filter'].value = 'year-desc';
    renderPapers();
    syncUrl();
    el['global-search'].focus();
  }

  function syncUrl() {
    if (!state.data) return;
    const params = new URLSearchParams();
    if (state.query) params.set('q', state.query);
    ['domain', 'rq', 'family', 'modelFamily', 'year', 'sort'].forEach(key => {
      const defaultValue = key === 'sort' ? 'year-desc' : 'all';
      if (state[key] !== defaultValue) params.set(key, state[key]);
    });
    if (state.page > 1) params.set('page', String(state.page));
    const query = params.toString();
    const hash = window.location.hash || '#papers';
    history.replaceState(null, '', `${window.location.pathname}${query ? `?${query}` : ''}${hash}`);
  }

  function setSidebar(open) {
    el.sidebar.classList.toggle('open', open);
    el['sidebar-scrim'].classList.toggle('visible', open);
    el['menu-button'].setAttribute('aria-expanded', String(open));
    if (open) el.sidebar.querySelector('.nav-item').focus();
    else if (window.innerWidth <= 700) el['menu-button'].focus();
  }

  function observeSections() {
    const observer = new IntersectionObserver(entries => {
      const visible = entries.filter(entry => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      document.querySelectorAll('.nav-item').forEach(link => {
        const active = link.getAttribute('href') === `#${visible.target.id}`;
        link.classList.toggle('active', active);
        if (active) link.setAttribute('aria-current', 'page');
        else link.removeAttribute('aria-current');
      });
    }, { rootMargin: '-20% 0px -60% 0px', threshold: [0, 0.1, 0.3] });
    document.querySelectorAll('.page-section').forEach(section => observer.observe(section));
  }

  function toggleTheme() {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = next;
    try { localStorage.setItem('uas-theme', next); } catch (_) { /* Theme remains available for this page. */ }
    syncThemeButton();
  }

  function syncThemeButton() {
    const dark = document.documentElement.dataset.theme === 'dark';
    el['theme-toggle'].setAttribute('aria-pressed', String(dark));
    el['theme-toggle'].setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    document.querySelector('meta[name="theme-color"]').content = dark ? '#101816' : '#f4f7f5';
  }

  async function copyText(text) {
    try {
      await navigator.clipboard.writeText(text);
      showToast('Citation key copied');
    } catch (_) {
      const area = document.createElement('textarea');
      area.value = text;
      area.style.position = 'fixed';
      area.style.opacity = '0';
      el['paper-dialog'].appendChild(area);
      area.select();
      const copied = document.execCommand('copy');
      area.remove();
      showToast(copied ? 'Citation key copied' : 'Copy failed; select the key manually');
    }
  }

  function showToast(message, actionLabel, actionFn) {
    clearTimeout(state.toastTimer);
    el.toast.textContent = '';
    const span = document.createElement('span');
    span.textContent = message;
    el.toast.appendChild(span);
    if (actionLabel && actionFn) {
      const button = document.createElement('button');
      button.className = 'toast-action';
      button.textContent = actionLabel;
      button.addEventListener('click', () => { actionFn(); el.toast.classList.remove('visible'); });
      el.toast.appendChild(button);
    }
    el.toast.classList.add('visible');
    state.toastTimer = setTimeout(() => el.toast.classList.remove('visible'), actionLabel ? 6000 : 2600);
  }

  function shortDomain(domain) {
    return { ADS: 'Driving', UAV: 'UAV', Robotics: 'Robotics', 'Cross-domain': 'Cross-domain' }[domain] || domain;
  }

  function normalize(value) {
    return String(value || '').toLocaleLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '');
  }

  function csvCell(value) {
    const text = String(value ?? '');
    return /[",\r\n]/.test(text) ? `"${text.replace(/"/g, '""')}"` : text;
  }

  function downloadBlob(blob, filename) {
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }

  function safeUrl(value) {
    try {
      const url = new URL(value, window.location.href);
      return ['http:', 'https:'].includes(url.protocol) ? escapeAttr(url.href) : '#';
    } catch (_) { return '#'; }
  }

  function escapeHtml(value) {
    return String(value ?? '').replace(/[&<>"']/g, character => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[character]);
  }

  function escapeAttr(value) {
    return escapeHtml(value).replace(/`/g, '&#96;');
  }

  function reducedMotion() {
    return window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  }
})();
