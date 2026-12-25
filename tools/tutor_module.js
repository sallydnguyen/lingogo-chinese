// ===== GIA SƯ 200 TỪ: kế hoạch 30 ngày · hội thoại tình huống · đo tiến bộ · lời nhắc gia sư AI =====
// Nguồn: tools/tutor_module.js (được tools/inject_tutor.py chèn vào index.html). Không sửa trực tiếp trong index.html.
const TUTOR_KEY = 'lingogo-zh-tutor-v1';
const TUTOR_ROLEPLAYS = /*__ROLEPLAYS__*/[];
const TUTOR_TOPICS = ['304', '305', '306', '307', '308', '309', '310', '311', '312', '313', '314', '315'];
// Ngày → chủ đề học. Mỗi tuần dồn vào 1 nhóm từ; ngày cuối tuần là ngày ôn + đo tiến bộ.
const TUTOR_PLAN = [
  { d: 1, w: 1, t: ['304'] }, { d: 2, w: 1, t: ['304'] }, { d: 3, w: 1, t: ['304'] },
  { d: 4, w: 1, t: ['305'] }, { d: 5, w: 1, t: ['305'] }, { d: 6, w: 1, t: ['305'] },
  { d: 7, w: 1, t: ['304', '305'], review: true },
  { d: 8, w: 2, t: ['306'] }, { d: 9, w: 2, t: ['306'] }, { d: 10, w: 2, t: ['306'] },
  { d: 11, w: 2, t: ['307'] }, { d: 12, w: 2, t: ['307'] }, { d: 13, w: 2, t: ['307'] },
  { d: 14, w: 2, t: ['306', '307'], review: true },
  { d: 15, w: 3, t: ['308'] }, { d: 16, w: 3, t: ['308'] }, { d: 17, w: 3, t: ['308'] },
  { d: 18, w: 3, t: ['309'] }, { d: 19, w: 3, t: ['309'] }, { d: 20, w: 3, t: ['309'] },
  { d: 21, w: 3, t: ['308', '309'], review: true },
  { d: 22, w: 4, t: ['310'] }, { d: 23, w: 4, t: ['310'] }, { d: 24, w: 4, t: ['311'] },
  { d: 25, w: 4, t: ['312'] }, { d: 26, w: 4, t: ['312'] }, { d: 27, w: 4, t: ['313'] },
  { d: 28, w: 4, t: ['310', '311', '312', '313'], review: true },
  { d: 29, w: 5, t: ['314'] }, { d: 30, w: 5, t: ['315'], review: true, final: true },
];
const TUTOR_WEEKS = {
  1: { name: 'Chào hỏi & giới thiệu', level: 'Dễ', roleplay: 'meet', topics: ['304', '305'] },
  2: { name: 'Ăn uống & gọi món', level: 'Dễ', roleplay: 'order', topics: ['306', '307'] },
  3: { name: 'Chỉ đường & giao thông', level: 'Vừa', roleplay: 'route', topics: ['308', '309'] },
  4: { name: 'Câu hỏi & thời gian', level: 'Vừa', roleplay: 'meet', topics: ['310', '311', '312', '313'] },
  5: { name: 'Cảm xúc & tổng kết', level: 'Khá', roleplay: 'order', topics: ['314', '315'] },
};
// Gợi ý nội dung nghe theo độ khó. Tên kênh/phim chỉ là gợi ý phổ biến: không tìm được thì thay bằng nội dung cùng trình độ.
const TUTOR_MEDIA = {
  'Dễ': [
    '📺 Hoạt hình thiếu nhi tiếng Trung (ví dụ Peppa Pig bản tiếng Trung), bật phụ đề chữ Hán',
    '🎧 Podcast học tiếng Trung dành cho người mới (ví dụ ChinesePod mức Newbie, Coffee Break Chinese)',
    '▶️ YouTube bài học phát âm và hội thoại ngắn (ví dụ Yoyo Chinese, Mandarin Corner)',
  ],
  'Vừa': [
    '▶️ YouTube hội thoại đời thường có phụ đề chữ Hán + pinyin (ví dụ Mandarin Corner)',
    '🎧 Podcast nói chậm (ví dụ Slow Chinese): nghe 1 lượt không nhìn chữ, rồi nghe lại có chữ',
    '📺 Sitcom gia đình ngắn tập (ví dụ 家有儿女), bật phụ đề chữ Hán',
  ],
  'Khá': [
    '📺 Phim/sitcom tiếng Trung, tắt phụ đề tiếng Việt, chỉ để phụ đề chữ Hán',
    '🎧 Podcast tốc độ tự nhiên: chỉ cần bắt từ khóa đã học, không cần hiểu hết',
    '▶️ Vlog ẩm thực hoặc du lịch tiếng Trung: tìm lại các từ gọi món, chỉ đường đã học',
  ],
};
const TUTOR_SPEAK_PROMPTS = [
  'Tự giới thiệu 30 giây: tên, quốc tịch, nghề nghiệp. Ghi âm lại và nghe lại một lần.',
  'Nói to 5 câu chào hỏi đã học với tốc độ chậm, rồi nhanh dần.',
  'Gọi một món ăn và một đồ uống bằng tiếng Trung, tự đóng cả vai khách lẫn nhân viên.',
  'Chỉ đường từ nhà bạn đến trạm xe gần nhất bằng các câu ngắn (一直走, 往右拐, 在...旁边).',
  'Tự hỏi và tự trả lời 5 câu hỏi dùng 什么 / 哪儿 / 几 / 怎么 / 为什么.',
  'Kể lịch một ngày của bạn: mấy giờ dậy, ăn, học, ngủ (dùng 点, 半, 先, 然后).',
  'Nói về cảm xúc hôm nay trong 3 câu dùng 很 / 有点儿 / 太...了.',
];

const TUTOR_SPEAK_BY_WEEK = { 1: [0, 1], 2: [2, 1], 3: [3, 1], 4: [4, 5], 5: [6, 1] };
const tz = (text) => h('span', { lang: 'zh-Hans', style: { fontSize: '1.2rem', lineHeight: 1.5 } }, text);
function tutorLoad() { try { return JSON.parse(localStorage.getItem(TUTOR_KEY)) || {}; } catch (e) { return {}; } }
function tutorSave(o) { try { localStorage.setItem(TUTOR_KEY, JSON.stringify(o)); } catch (e) {} }
function tutorTopic(id) { return ((DATA.zh && DATA.zh.topics) || []).find((t) => t.id === id); }
function tutorTasks(p) {
  const w = TUTOR_WEEKS[p.w];
  return [
    { k: 'learn', ico: '📚', label: 'Học từ mới trong app', min: 15 },
    { k: 'shadow', ico: '🗣️', label: 'Shadowing: nghe, lặp lại ngay, 5 câu', min: 10 },
    { k: 'media', ico: '🎧', label: 'Nghe/xem nội dung tiếng Trung (mức ' + w.level + ')', min: 15 },
    { k: 'speak', ico: '💬', label: p.review ? 'Hội thoại tình huống + đo tiến bộ tuần' : 'Bài nói của ngày', min: 10 },
  ];
}
function tutorDayDone(st, p) { return tutorTasks(p).every((t) => st.done && st.done['d' + p.d + ':' + t.k]); }
function tutorShadowSentences(p) {
  const words = p.t.flatMap((id) => (tutorTopic(id) || { vocab: [] }).vocab);
  if (!words.length) return [];
  const out = [];
  for (let i = 0; i < 5; i++) out.push(words[(p.d * 5 + i * 3) % words.length]);
  return [...new Map(out.map((v) => [v.id, v])).values()];
}
function tutorOpenTopic(id, close) {
  const t = tutorTopic(id);
  if (!t || !t.lessons) return;
  let i = t.lessons.findIndex((l, n) => !lessonDone(t, n));
  if (i < 0) i = 0;
  close();
  lessonView(t, i);
}
function tutorSim(a, b) { // độ khớp ký tự (LCS) giữa câu mẫu và câu nhận dạng được
  const x = [...a.replace(/[^\u4e00-\u9fff]/g, '')], y = [...b.replace(/[^\u4e00-\u9fff]/g, '')];
  if (!x.length) return { pct: 0, miss: [] };
  const dp = Array.from({ length: x.length + 1 }, () => new Array(y.length + 1).fill(0));
  for (let i = 1; i <= x.length; i++) for (let j = 1; j <= y.length; j++)
    dp[i][j] = x[i - 1] === y[j - 1] ? dp[i - 1][j - 1] + 1 : Math.max(dp[i - 1][j], dp[i][j - 1]);
  const used = new Set(); let i = x.length, j = y.length;
  while (i > 0 && j > 0) {
    if (x[i - 1] === y[j - 1]) { used.add(i - 1); i--; j--; } else if (dp[i - 1][j] >= dp[i][j - 1]) i--; else j--;
  }
  return { pct: Math.round(dp[x.length][y.length] / x.length * 100), miss: x.filter((_, n) => !used.has(n)) };
}
function tutorMicBtn(target) {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const out = h('div', { class: 'small muted', style: { marginTop: '6px' } });
  const btn = h('button', { class: 'ghost', style: { padding: '6px 12px', minHeight: '34px' }, onclick: () => {
    if (!SR) { out.textContent = 'Trình duyệt này chưa hỗ trợ nhận giọng nói. Hãy thử Chrome hoặc Safari mới.'; return; }
    const rec = new SR(); rec.lang = 'zh-CN'; rec.interimResults = false; rec.maxAlternatives = 1;
    out.textContent = '🎤 Đang nghe... hãy đọc to câu trên';
    rec.onresult = (e) => {
      const said = e.results[0][0].transcript, r = tutorSim(target, said);
      out.replaceChildren(h('div', {}, 'Máy nghe được: ', h('b', { lang: 'zh-Hans' }, said)),
        h('div', {}, 'Khớp chữ: ', h('b', {}, r.pct + '%'), r.miss.length ? ' · chưa khớp: ' + r.miss.join(' ') + '. Nghe lại mẫu, chú ý thanh điệu.' : ' · rất tốt!'),
        h('div', { class: 'muted' }, 'Lưu ý: đây là so khớp chữ nhận dạng được, không chấm riêng từng thanh điệu.'));
    };
    rec.onerror = () => { out.textContent = 'Không nghe được. Kiểm tra quyền micro rồi thử lại.'; };
    try { rec.start(); } catch (e) { out.textContent = 'Không bật được micro.'; }
  } }, '🎤 Đọc lại câu này');
  return h('div', {}, btn, out);
}

function openTutor(startTab) {
  if (document.getElementById('tutor-ov')) return;
  if (!document.getElementById('tutor-css')) {
    const st = document.createElement('style'); st.id = 'tutor-css';
    st.textContent = '#tutor-ov{position:fixed;inset:0;z-index:98;background:var(--bg);overflow-y:auto;-webkit-overflow-scrolling:touch}' +
      '#tutor-ov .tw{max-width:560px;margin:0 auto;padding:14px 16px 40px}' +
      '.tu-card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px;margin:10px 0;box-shadow:var(--card-shadow)}' +
      '.tu-tabs{display:flex;gap:6px;overflow-x:auto;margin:10px 0}.tu-tabs button{white-space:nowrap}' +
      '.tu-tabs .on{background:var(--teal);color:var(--teal-ink);border-color:var(--teal)}' +
      '.tu-bar{height:8px;border-radius:6px;background:var(--sunk);overflow:hidden}.tu-bar i{display:block;height:100%;background:var(--teal)}' +
      '.tu-row{display:flex;gap:10px;align-items:center;padding:8px 0;border-top:1px solid var(--line)}' +
      '.tu-opt{display:block;width:100%;text-align:left;margin:8px 0;padding:12px;border-radius:12px;border:1px solid var(--line);background:var(--surface);color:var(--ink)}' +
      '.tu-opt:disabled{color:var(--ink);opacity:1}.tu-opt.good{background:var(--good-bg);border-color:var(--good)}.tu-opt.bad{background:var(--bad-bg);border-color:var(--bad)}' +
      '.tu-bubble{background:var(--teal-soft);border-radius:14px;padding:12px;margin:8px 0}' +
      '.tu-done{opacity:.6}';
    document.head.appendChild(st);
  }
  const ov = h('div', { id: 'tutor-ov' });
  document.body.appendChild(ov);
  const close = () => { ov.remove(); try { document.body.style.overflow = ''; } catch (e) {} };
  document.body.style.overflow = 'hidden';
  const state = { tab: startTab || 'plan', open: null, rp: null, quiz: null, copied: false };
  const stor = tutorLoad(); stor.done = stor.done || {}; stor.weeks = stor.weeks || {};
  if (!stor.start) { stor.start = new Date().toISOString().slice(0, 10); tutorSave(stor); }
  const today = () => (TUTOR_PLAN.find((p) => !tutorDayDone(stor, p)) || TUTOR_PLAN[29]);

  function render() {
    const tabs = [['plan', '📅 Kế hoạch'], ['talk', '💬 Hội thoại'], ['prog', '📈 Tiến bộ'], ['ai', '🤖 Gia sư AI']];
    const body = state.tab === 'plan' ? viewPlan() : state.tab === 'talk' ? viewTalk() : state.tab === 'prog' ? viewProg() : viewAi();
    ov.replaceChildren(h('div', { class: 'tw' },
      h('div', { class: 'row between', style: { alignItems: 'center' } }, h('h2', { style: { margin: 0 } }, '🧑‍🏫 Gia sư tiếng Trung'),
        h('button', { class: 'ghost', onclick: close }, '✕ Đóng')),
      h('div', { class: 'tu-tabs' }, ...tabs.map(([k, l]) => h('button', { class: 'ghost' + (state.tab === k ? ' on' : ''), onclick: () => { state.tab = k; state.rp = null; state.quiz = null; render(); } }, l))),
      body));
  }

  // ---------- Kế hoạch ----------
  function viewPlan() {
    const done = TUTOR_PLAN.filter((p) => tutorDayDone(stor, p)).length, td = today();
    const openDay = state.open == null ? td.d : state.open;
    const dayCard = (p) => {
      const isOpen = openDay === p.d, fin = tutorDayDone(stor, p), w = TUTOR_WEEKS[p.w];
      const head = h('div', { class: 'row between', style: { alignItems: 'center', cursor: 'pointer' }, onclick: () => { state.open = isOpen ? -1 : p.d; render(); } },
        h('div', {}, h('b', {}, (fin ? '✅ ' : '') + 'Ngày ' + p.d), h('span', { class: 'small muted' }, ' · ' + p.t.map((id) => (tutorTopic(id) || {}).sub || id).join(' + '))),
        h('span', {}, isOpen ? '▲' : '▼'));
      if (!isOpen) return h('div', { class: 'tu-card' + (fin ? ' tu-done' : '') }, head);
      const tasks = tutorTasks(p).map((t) => {
        const key = 'd' + p.d + ':' + t.k, on = !!stor.done[key];
        const detail = [];
        if (t.k === 'learn') detail.push(...p.t.map((id) => h('button', { class: 'ghost', style: { margin: '4px 6px 0 0' }, onclick: () => tutorOpenTopic(id, close) }, '▶ ' + ((tutorTopic(id) || {}).sub || id))));
        if (t.k === 'shadow') {
          detail.push(h('div', { class: 'small muted' }, 'Bấm nghe, dừng lại, lặp lại thật to đúng nhịp và ngữ điệu. Lần 2 dùng nút nghe chậm.'));
          tutorShadowSentences(p).forEach((v) => detail.push(h('div', { class: 'tu-row' },
            h('div', { style: { flex: 1 } }, tz(v.ex), h('div', { class: 'small muted' }, v.exr), h('div', { class: 'small muted' }, v.exm)),
            spk('zh', v.ex, { cls: 'big' }), spk('zh', v.ex, { slow: true, cls: 'big' }))));
        }
        if (t.k === 'media') detail.push(...TUTOR_MEDIA[w.level].map((x) => h('div', { class: 'small' }, x)), h('div', { class: 'small muted' }, 'Mục tiêu: bắt được từ đã học, không cần hiểu hết.'));
        if (t.k === 'speak') {
          if (p.review) detail.push(h('button', { class: 'ghost', onclick: () => { state.tab = 'talk'; state.rp = null; render(); } }, '💬 Làm hội thoại tình huống'),
            h('button', { class: 'ghost', style: { marginLeft: '6px' }, onclick: () => { state.tab = 'prog'; render(); } }, '📈 Làm bài đo tuần ' + p.w));
          else { const pool = TUTOR_SPEAK_BY_WEEK[p.w]; detail.push(h('div', { class: 'small' }, TUTOR_SPEAK_PROMPTS[pool[p.d % pool.length]])); }
        }
        return h('div', { class: 'tu-row', style: { alignItems: 'flex-start' } },
          h('input', { type: 'checkbox', checked: on, style: { width: '22px', height: '22px', marginTop: '2px' }, onchange: (e) => { stor.done[key] = e.target.checked ? 1 : 0; tutorSave(stor); render(); } }),
          h('div', { style: { flex: 1 } }, h('b', {}, t.ico + ' ' + t.label), h('span', { class: 'small muted' }, ' · ~' + t.min + ' phút'), h('div', {}, ...detail)));
      });
      return h('div', { class: 'tu-card' }, head, h('div', { class: 'small muted', style: { margin: '6px 0' } }, 'Tuần ' + p.w + ' · ' + w.name + (p.final ? ' · NGÀY TỔNG KẾT' : p.review ? ' · ngày ôn tập' : '')), ...tasks,
        h('div', { class: 'small muted', style: { marginTop: '8px' } }, 'Tổng ~50 phút. Bận thì làm 20 phút: học từ mới + shadowing, bỏ mục nghe.'));
    };
    const weekBlocks = [1, 2, 3, 4, 5].map((w) => h('div', {}, h('h3', { style: { margin: '16px 0 0' } }, 'Tuần ' + w + ': ' + TUTOR_WEEKS[w].name), ...TUTOR_PLAN.filter((p) => p.w === w).map(dayCard)));
    return h('div', {},
      h('div', { class: 'tu-card' }, h('b', {}, 'Hoàn thành ' + done + '/30 ngày'), h('div', { class: 'tu-bar', style: { margin: '8px 0' } }, h('i', { style: { width: (done / 30 * 100) + '%' } })),
        h('div', { class: 'small muted' }, 'Hôm nay: Ngày ' + td.d + '. Bắt đầu từ ' + stor.start + '. Mỗi ngày tick đủ 4 mục để tính hoàn thành. 12 chủ đề, 200 từ nằm ở danh mục "Gia sư 200 từ" trong app.')),
      ...weekBlocks);
  }

  // ---------- Hội thoại ----------
  function viewTalk() {
    if (!state.rp) {
      return h('div', {}, h('p', { class: 'small muted' }, 'Chọn một tình huống. Bạn chọn câu trả lời, app sửa lỗi ngay sau mỗi câu và cho bạn đọc lại để so khớp phát âm.'),
        ...TUTOR_ROLEPLAYS.map((sc) => h('button', { class: 'tu-opt', onclick: () => { state.rp = { sc, i: 0, picked: null, score: 0, wrong: [], pin: false }; render(); } },
          h('b', {}, sc.emoji + ' ' + sc.title), h('div', { class: 'small muted' }, sc.intro))));
    }
    const rp = state.rp, sc = rp.sc;
    if (rp.i >= sc.turns.length) {
      const total = sc.turns.length;
      return h('div', { class: 'tu-card' }, h('h3', {}, '🎉 Hoàn thành: ' + sc.title), h('p', {}, 'Đúng ngay lần đầu: ', h('b', {}, rp.score + '/' + total)),
        rp.wrong.length ? h('div', {}, h('b', {}, 'Cần sửa:'), ...rp.wrong.map((w) => h('div', { class: 'tu-row' }, h('div', { style: { flex: 1 } },
          h('div', { class: 'small muted' }, 'Bạn chọn: ' + w.pick), h('div', {}, '✅ ', tz(w.right.t), h('div', { class: 'small muted' }, w.right.r + ' · ' + w.right.m), h('div', { class: 'small' }, w.fb))), spk('zh', w.right.t, { cls: 'big' })))) : h('p', {}, 'Không sai câu nào, rất tốt!'),
        h('div', { class: 'row', style: { gap: '8px', marginTop: '10px' } }, h('button', { onclick: () => { state.rp = { sc, i: 0, picked: null, score: 0, wrong: [], pin: false }; render(); } }, 'Làm lại'),
          h('button', { class: 'ghost', onclick: () => { state.rp = null; render(); } }, 'Chọn tình huống khác')));
    }
    const turn = sc.turns[rp.i], npc = turn.npc, picked = rp.picked;
    const right = turn.options.find((o) => o.ok);
    return h('div', {},
      h('div', { class: 'small muted' }, sc.emoji + ' ' + sc.title + ' · câu ' + (rp.i + 1) + '/' + sc.turns.length),
      h('div', { class: 'tu-bubble' }, h('div', { class: 'small muted' }, npc.s), h('div', { class: 'row', style: { alignItems: 'center', gap: '8px' } }, h('div', { style: { flex: 1 } }, tz(npc.t),
        rp.pin || picked ? h('div', { class: 'small muted' }, npc.r) : null, picked ? h('div', { class: 'small muted' }, npc.m) : null), spk('zh', npc.t, { cls: 'big' }), spk('zh', npc.t, { slow: true, cls: 'big' })),
        h('button', { class: 'ghost', style: { marginTop: '6px', padding: '4px 10px', minHeight: '30px' }, onclick: () => { rp.pin = !rp.pin; render(); } }, rp.pin ? 'Ẩn pinyin' : 'Hiện pinyin')),
      h('div', { class: 'small muted' }, 'Bạn trả lời thế nào?'),
      ...turn.options.map((o) => {
        const cls = 'tu-opt' + (picked ? (o === right ? ' good' : o === picked ? ' bad' : '') : '');
        return h('button', { class: cls, disabled: !!picked, onclick: () => {
          rp.picked = o;
          if (o.ok) { if (!rp.retry) rp.score++; } else rp.wrong.push({ pick: o.t, right, fb: o.fb });
          render();
        } }, tz(o.t), (rp.pin || picked) ? h('div', { class: 'small muted' }, o.r) : null, picked ? h('div', { class: 'small muted' }, o.m) : null);
      }),
      picked ? h('div', { class: 'tu-card' }, h('b', {}, picked.ok ? '✅ Chính xác' : '❌ Chưa đúng'), h('div', { style: { margin: '6px 0' } }, picked.fb),
        picked.ok ? null : h('div', {}, h('b', {}, 'Câu đúng: '), tz(right.t), h('div', { class: 'small muted' }, right.r + ' · ' + right.m), h('div', { class: 'small', style: { marginTop: '4px' } }, right.fb)),
        h('div', { class: 'small', style: { marginTop: '8px' } }, h('b', {}, 'Luyện phát âm câu đúng: '), spk('zh', right.t, { cls: 'big' }), spk('zh', right.t, { slow: true, cls: 'big' })),
        tutorMicBtn(right.t),
        h('button', { style: { marginTop: '10px' }, onclick: () => { rp.i++; rp.picked = null; render(); } }, rp.i + 1 >= sc.turns.length ? 'Xem kết quả' : 'Câu tiếp theo →')) : null);
  }

  // ---------- Tiến bộ ----------
  function weekWords(w) {
    const ids = [];
    for (let k = 1; k <= w; k++) ids.push(...TUTOR_WEEKS[k].topics);
    return ids.flatMap((id) => (tutorTopic(id) || { vocab: [] }).vocab);
  }
  function viewProg() {
    if (state.quiz) return viewQuiz();
    const rows = [1, 2, 3, 4, 5].map((w) => {
      const r = stor.weeks[w], pass = r && r.pct >= 80;
      return h('div', { class: 'tu-card' }, h('div', { class: 'row between', style: { alignItems: 'center' } },
        h('div', {}, h('b', {}, 'Tuần ' + w + ': ' + TUTOR_WEEKS[w].name), h('div', { class: 'small muted' }, r ? ('Gần nhất ' + r.date + ': ' + r.score + '/' + r.total + ' (' + r.pct + '%) ' + (pass ? '✅ đạt' : '🔁 ôn thêm') + ' · tự chấm shadowing ' + (r.shadow || '–') + '/5 · nghe hiểu ' + (r.listen == null ? '–' : r.listen + '%')) : 'Chưa làm bài đo')),
        h('button', { class: 'ghost', onclick: () => { startQuiz(w); } }, r ? 'Làm lại' : 'Làm bài')));
    });
    return h('div', {}, h('p', { class: 'small muted' }, 'Mỗi cuối tuần làm 3 phép đo: (1) quiz 10 từ đã học tới tuần đó, đạt từ 80%; (2) tự chấm shadowing 1–5; (3) nghe 1 phút tiếng Trung và ước lượng % hiểu. Xem 3 số đi lên theo tuần là biết có tiến bộ.'), ...rows);
  }
  function startQuiz(w) {
    const pool = weekWords(w), pick = [...pool].sort(() => Math.random() - 0.5).slice(0, 10);
    state.quiz = { w, i: 0, score: 0, picked: null, finished: false, items: pick.map((v) => ({ v, opts: [v, ...pool.filter((x) => x.m !== v.m).sort(() => Math.random() - 0.5).slice(0, 3)].sort(() => Math.random() - 0.5) })) };
    render();
  }
  function viewQuiz() {
    const q = state.quiz;
    if (q.finished) {
      const pct = Math.round(q.score / q.items.length * 100);
      let shadow = 3, listen = 50;
      return h('div', { class: 'tu-card' }, h('h3', {}, 'Kết quả tuần ' + q.w + ': ' + q.score + '/' + q.items.length + ' (' + pct + '%)'), h('p', {}, pct >= 80 ? '✅ Đạt. Sang tuần mới.' : '🔁 Dưới 80%: ôn lại các chủ đề tuần này rồi làm lại.'),
        h('label', { class: 'small' }, 'Tự chấm shadowing (1–5): ', h('input', { type: 'number', min: 1, max: 5, value: shadow, style: { width: '60px' }, oninput: (e) => { shadow = +e.target.value; } })),
        h('br'), h('label', { class: 'small' }, 'Nghe 1 phút, hiểu khoảng (%): ', h('input', { type: 'number', min: 0, max: 100, value: listen, style: { width: '70px' }, oninput: (e) => { listen = +e.target.value; } })),
        h('div', { style: { marginTop: '10px' } }, h('button', { onclick: () => {
          stor.weeks[q.w] = { score: q.score, total: q.items.length, pct, date: new Date().toISOString().slice(0, 10), shadow, listen }; tutorSave(stor); state.quiz = null; render();
        } }, 'Lưu kết quả')));
    }
    const it = q.items[q.i];
    return h('div', {}, h('div', { class: 'small muted' }, 'Bài đo tuần ' + q.w + ' · ' + (q.i + 1) + '/' + q.items.length),
      h('div', { class: 'tu-bubble' }, h('div', { class: 'row', style: { alignItems: 'center', gap: '8px' } }, h('div', { style: { flex: 1 } }, tz(it.v.w), q.picked ? h('div', { class: 'small muted' }, it.v.r) : null), spk('zh', it.v.w, { cls: 'big' }))),
      ...it.opts.map((o) => h('button', { class: 'tu-opt' + (q.picked ? (o === it.v ? ' good' : o === q.picked ? ' bad' : '') : ''), disabled: !!q.picked, onclick: () => { q.picked = o; if (o === it.v) q.score++; render(); } }, o.m)),
      q.picked ? h('button', { onclick: () => { q.picked = null; q.i++; if (q.i >= q.items.length) q.finished = true; render(); } }, q.i + 1 >= q.items.length ? 'Xem kết quả' : 'Tiếp →') : null);
  }

  // ---------- Gia sư AI ----------
  function viewAi() {
    const prompt = 'Hãy đóng vai một gia sư tiếng Trung cá nhân hóa cho tôi. Trong 5 tuần giúp tôi: (1) Dạy 200 từ vựng thông dụng nhất nhóm theo chào hỏi, ăn uống, chỉ đường, câu hỏi, thời gian, cảm xúc, kèm phát âm, cách dùng, ví dụ và mẹo ghi nhớ. (2) Trò chuyện thực hành với tôi về các chủ đề hàng ngày như gọi món, hỏi đường, làm quen. (3) Sửa lỗi ngữ pháp và phát âm của tôi sau mỗi câu. (4) Xây kế hoạch đắm chìm 30 ngày tại nhà: phim/YouTube/podcast theo độ khó, bài luyện nói + shadowing hằng ngày, lịch thực tế và cách đo tiến bộ mỗi tuần. Tôi đang học theo app Lingogo Chinese, danh mục "Gia sư 200 từ". Bắt đầu bằng việc hỏi trình độ hiện tại của tôi.';
    const ta = h('textarea', { readonly: true, rows: 9, style: { width: '100%', boxSizing: 'border-box', fontSize: '.85rem' } }, prompt);
    return h('div', {}, h('div', { class: 'tu-card' }, h('b', {}, 'Muốn trò chuyện tự do với gia sư AI?'),
      h('p', { class: 'small' }, 'App này chạy offline nên chưa tích hợp AI trò chuyện tự do. Bạn có thể dán lời nhắc dưới đây vào Claude (hoặc AI khác) để có gia sư hỏi trình độ, trò chuyện và sửa lỗi từng câu, rồi quay lại app để học từ và theo kế hoạch.'),
      ta,
      h('div', { class: 'row', style: { gap: '8px', marginTop: '10px' } },
        h('button', { onclick: async () => { try { await navigator.clipboard.writeText(prompt); state.copied = true; } catch (e) { ta.select(); try { document.execCommand('copy'); state.copied = true; } catch (e2) {} } render(); } }, state.copied ? '✅ Đã sao chép' : '📋 Sao chép lời nhắc'),
        h('a', { href: 'https://claude.ai/new', target: '_blank', rel: 'noopener', class: 'btn ghost', style: { padding: '10px 14px', border: '1px solid var(--line)', borderRadius: '12px' } }, 'Mở Claude ↗'))));
  }
  render();
}

// Nút "Gia sư" cạnh nút Lộ trình ở đầu trang
function langSwitch() {
  return h('span', { style: { display: 'inline-flex', gap: '6px', alignItems: 'center' } },
    h('button', { class: 'langchip', 'aria-label': 'Gia sư tiếng Trung', title: 'Gia sư: kế hoạch 30 ngày, hội thoại, đo tiến bộ', onclick: () => openTutor() }, h('span', {}, '🧑‍🏫 Gia sư')),
    langSwitchBase());
}
