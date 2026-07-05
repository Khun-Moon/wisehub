#!/usr/bin/env python3
"""Build the Wise Hub prototype HTML file."""

html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Wise Hub — Inclusive Job Design Tool</title>
<style>
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --teal:#0d9488;--teal-dark:#0f766e;--teal-light:#ccfbf1;--teal-mid:#5eead4;
  --amber:#f59e0b;--amber-light:#fef3c7;
  --slate:#1e293b;--slate-mid:#475569;--slate-light:#f1f5f9;
  --white:#fff;--border:#e2e8f0;
  --r:12px;--sh:0 4px 24px rgba(0,0,0,.08);--shsm:0 1px 4px rgba(0,0,0,.06)
}
html{scroll-behavior:smooth}
body{font-family:'Segoe UI',system-ui,sans-serif;background:var(--slate-light);color:var(--slate);min-height:100vh;line-height:1.6}
nav{background:var(--white);border-bottom:1px solid var(--border);padding:0 24px;display:flex;align-items:center;gap:12px;height:60px;position:sticky;top:0;z-index:100;box-shadow:var(--shsm)}
.ni{width:34px;height:34px;background:var(--teal);border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:18px}
.nb{font-weight:700;font-size:17px}
.ns{font-size:12px;color:var(--slate-mid);margin-left:auto}
#pb{height:4px;background:var(--teal-light);position:sticky;top:60px;z-index:99}
#pf{height:100%;background:var(--teal);width:0%;transition:width .4s}
.screen{display:none}.screen.active{display:block}
#s0{min-height:calc(100vh - 64px);display:none;flex-direction:column;align-items:center;justify-content:center;padding:60px 24px;text-align:center;background:linear-gradient(135deg,#f0fdfa,#e0f2fe)}
#s0.active{display:flex}
.hbadge{display:inline-flex;align-items:center;gap:6px;background:var(--teal-light);color:var(--teal-dark);font-size:13px;font-weight:600;padding:6px 14px;border-radius:999px;margin-bottom:24px}
.htitle{font-size:clamp(26px,5vw,48px);font-weight:800;max-width:700px;line-height:1.2;margin-bottom:16px}
.htitle span{color:var(--teal)}
.hsub{font-size:17px;color:var(--slate-mid);max-width:560px;margin-bottom:40px}
.hpills{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-bottom:48px}
.pill{background:var(--white);border:1px solid var(--border);border-radius:999px;padding:8px 16px;font-size:14px;color:var(--slate-mid)}
.btnp{background:var(--teal);color:var(--white);border:none;border-radius:var(--r);padding:16px 40px;font-size:16px;font-weight:700;cursor:pointer;transition:background .2s,transform .1s;display:inline-flex;align-items:center;gap:8px}
.btnp:hover{background:var(--teal-dark);transform:translateY(-1px)}
.hnote{font-size:13px;color:var(--slate-mid);margin-top:16px}
.fw{max-width:720px;margin:0 auto;padding:40px 24px 80px}
.si{display:flex;align-items:center;gap:6px;margin-bottom:32px}
.sd{width:28px;height:28px;border-radius:50%;background:var(--border);color:var(--slate-mid);font-size:12px;font-weight:700;display:flex;align-items:center;justify-content:center;transition:all .3s;flex-shrink:0}
.sd.active{background:var(--teal);color:var(--white)}.sd.done{background:var(--teal-dark);color:var(--white)}
.sl{flex:1;height:2px;background:var(--border);border-radius:2px}.sl.done{background:var(--teal)}
.fc{background:var(--white);border-radius:var(--r);box-shadow:var(--sh);padding:36px;margin-bottom:20px}
.fc h2{font-size:22px;font-weight:700;margin-bottom:6px}
.sub{font-size:14px;color:var(--slate-mid);margin-bottom:28px}
.fld{margin-bottom:22px}
.fld label{display:block;font-size:14px;font-weight:600;margin-bottom:8px}
.req{color:var(--teal)}
.fld input,.fld select,.fld textarea{width:100%;padding:11px 14px;border:1.5px solid var(--border);border-radius:8px;font-size:15px;color:var(--slate);background:var(--white);transition:border-color .2s;font-family:inherit}
.fld input:focus,.fld select:focus,.fld textarea:focus{outline:none;border-color:var(--teal);box-shadow:0 0 0 3px rgba(13,148,136,.1)}
.fld textarea{resize:vertical;min-height:90px}
.em{color:#dc2626;font-size:13px;margin-top:6px;display:none}
.fld.err .em{display:block}.fld.err input,.fld.err select,.fld.err textarea{border-color:#dc2626}
.cg{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.ci,.ri{display:flex;align-items:flex-start;gap:10px;background:var(--slate-light);border:1.5px solid var(--border);border-radius:8px;padding:12px;cursor:pointer;transition:border-color .2s,background .2s}
.ri{align-items:center;padding:12px 16px}
.ci:hover,.ri:hover{border-color:var(--teal)}
.ci.sel,.ri.sel{border-color:var(--teal);background:var(--teal-light)}
.ci input,.ri input{display:none}
.cb{width:18px;height:18px;border:2px solid var(--border);border-radius:4px;flex-shrink:0;margin-top:2px;display:flex;align-items:center;justify-content:center;background:var(--white);transition:all .2s}
.ci.sel .cb{background:var(--teal);border-color:var(--teal)}
.ci.sel .cb::after{content:'✓';color:white;font-size:11px;font-weight:700}
.rdot{width:18px;height:18px;border:2px solid var(--border);border-radius:50%;flex-shrink:0;background:var(--white);display:flex;align-items:center;justify-content:center;transition:all .2s}
.ri.sel .rdot{border-color:var(--teal)}
.ri.sel .rdot::after{content:'';width:8px;height:8px;background:var(--teal);border-radius:50%;display:block}
.cl,.rl{font-size:14px;line-height:1.4}
.rg{display:flex;flex-direction:column;gap:8px}
.rdi{background:var(--slate-light);border:1.5px solid var(--border);border-radius:8px;padding:14px}
.ril{font-size:13px;font-weight:600;margin-bottom:10px;display:block}
.ros{display:flex;gap:6px}
.rb{flex:1;text-align:center;padding:7px 4px;border:1.5px solid var(--border);border-radius:6px;font-size:12px;cursor:pointer;background:var(--white);transition:all .2s;font-weight:500}
.rb:hover{border-color:var(--teal)}
.rb.sr{background:#dcfce7;border-color:#16a34a;color:#15803d;font-weight:700}
.rb.sp{background:var(--amber-light);border-color:var(--amber);color:#92400e;font-weight:700}
.rb.sn{background:#fee2e2;border-color:#ef4444;color:#b91c1c;font-weight:700}
.fn{display:flex;justify-content:space-between;align-items:center;margin-top:28px}
.btnb{background:transparent;border:1.5px solid var(--border);border-radius:var(--r);padding:12px 24px;font-size:15px;font-weight:600;color:var(--slate-mid);cursor:pointer;transition:all .2s}
.btnb:hover{border-color:var(--slate-mid);color:var(--slate)}
.btnn{background:var(--teal);color:var(--white);border:none;border-radius:var(--r);padding:13px 28px;font-size:15px;font-weight:700;cursor:pointer;transition:all .2s}
.btnn:hover{background:var(--teal-dark)}
#sload{min-height:calc(100vh - 64px);display:none;flex-direction:column;align-items:center;justify-content:center;gap:20px;background:linear-gradient(135deg,#f0fdfa,#e0f2fe)}
#sload.active{display:flex}
.lr{width:64px;height:64px;border:5px solid var(--teal-light);border-top-color:var(--teal);border-radius:50%;animation:spin .9s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.lt{font-size:17px;font-weight:600}.ls{font-size:14px;color:var(--slate-mid)}
#sout{display:none}#sout.active{display:block}
.oh{background:linear-gradient(135deg,var(--teal),var(--teal-dark));color:var(--white);padding:48px 24px 64px;text-align:center}
.oh h1{font-size:clamp(22px,4vw,34px);font-weight:800;margin-bottom:10px}
.oh p{font-size:16px;opacity:.88;max-width:560px;margin:0 auto}
.ob{max-width:860px;margin:-32px auto 60px;padding:0 20px}
.rbadge{background:var(--white);border-radius:var(--r);box-shadow:var(--sh);padding:24px 28px;margin-bottom:24px;display:flex;align-items:center;gap:20px}
.bsc{width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:800;flex-shrink:0}
.bsc.hi{background:#dcfce7;color:#15803d}.bsc.mi{background:var(--amber-light);color:#92400e}.bsc.lo{background:#fee2e2;color:#b91c1c}
.btxt h3{font-size:17px;font-weight:700;margin-bottom:4px}.btxt p{font-size:14px;color:var(--slate-mid)}
.os{background:var(--white);border-radius:var(--r);box-shadow:var(--sh);padding:28px 32px;margin-bottom:20px}
.os h2{font-size:18px;font-weight:800;color:var(--teal-dark);margin-bottom:18px;display:flex;align-items:center;gap:10px;border-bottom:2px solid var(--teal-light);padding-bottom:12px}
.os h3{font-size:15px;font-weight:700;margin:18px 0 10px}
.rc{border:1.5px solid var(--border);border-radius:10px;padding:20px;margin-bottom:16px;transition:border-color .2s}
.rc:hover{border-color:var(--teal)}
.rh{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;margin-bottom:14px;flex-wrap:wrap}
.rtl{font-size:16px;font-weight:700}
.ct{font-size:11px;font-weight:700;padding:3px 10px;border-radius:999px;white-space:nowrap}
.ctl{background:#dcfce7;color:#15803d}.ctm{background:var(--amber-light);color:#92400e}.cth{background:#fee2e2;color:#b91c1c}
.rr{display:flex;gap:8px;font-size:14px;margin-bottom:6px}
.rr .lb{font-weight:600;min-width:130px;color:var(--slate-mid);flex-shrink:0}
.tl{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.tg{background:var(--teal-light);color:var(--teal-dark);font-size:12px;padding:3px 10px;border-radius:999px;font-weight:500}
.tgg{background:#dcfce7;color:#15803d}.tga{background:var(--amber-light);color:#92400e}
.wt{width:100%;border-collapse:collapse;font-size:13px}
.wt th{background:var(--teal-light);color:var(--teal-dark);padding:10px 12px;text-align:left;font-weight:700}
.wt td{padding:10px 12px;border-bottom:1px solid var(--border);vertical-align:top}
.wt tr:last-child td{border-bottom:none}.wt tr:nth-child(even) td{background:#fafafa}
.yes{color:#16a34a;font-weight:700}
.stps{list-style:none;counter-reset:s}
.stps li{counter-increment:s;display:flex;gap:14px;align-items:flex-start;margin-bottom:12px;font-size:14px}
.stps li::before{content:counter(s);width:26px;height:26px;border-radius:50%;background:var(--teal);color:white;font-weight:700;font-size:12px;flex-shrink:0;display:flex;align-items:center;justify-content:center;margin-top:1px}
.fc2{display:flex;gap:12px;align-items:flex-start;background:var(--amber-light);border:1px solid #fde68a;border-radius:8px;padding:12px 16px;margin-bottom:10px;font-size:14px}
.fi{font-size:18px;flex-shrink:0}
.acs{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}
.ac{background:var(--slate-light);border:1.5px solid var(--border);border-radius:10px;padding:18px}
.aw{font-size:11px;font-weight:700;color:var(--teal);text-transform:uppercase;letter-spacing:.05em;margin-bottom:6px}
.ac p{font-size:14px;line-height:1.5}
.ctas{background:linear-gradient(135deg,var(--teal),var(--teal-dark));border-radius:var(--r);padding:36px 32px;text-align:center;color:var(--white);margin-bottom:20px}
.ctas h2{font-size:22px;font-weight:800;margin-bottom:8px}
.ctas p{font-size:15px;opacity:.88;margin-bottom:24px}
.ctab{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.ctaw{background:var(--white);color:var(--teal-dark);border:none;border-radius:8px;padding:12px 24px;font-size:15px;font-weight:700;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.ctao{background:transparent;color:var(--white);border:2px solid rgba(255,255,255,.6);border-radius:8px;padding:12px 24px;font-size:15px;font-weight:700;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;gap:6px}
.btnr{background:transparent;border:1.5px solid var(--border);border-radius:8px;padding:10px 20px;font-size:14px;color:var(--slate-mid);cursor:pointer;margin:0 auto 40px;display:block}
.disc{font-size:12px;color:var(--slate-mid);background:var(--white);border-radius:8px;padding:14px 18px;border:1px solid var(--border);margin-bottom:40px}
.ga{background:#fff7ed;border:1.5px solid #fed7aa;border-radius:10px;padding:14px 18px;margin-bottom:14px;font-size:14px;color:#9a3412}
.ga strong{display:block;margin-bottom:3px}
.ib{background:var(--teal-light);border:1px solid var(--teal-mid);border-radius:8px;padding:14px 18px;font-size:14px;color:var(--teal-dark);margin-bottom:12px}
@media(max-width:600px){.fc{padding:22px 18px}.os{padding:20px 16px}.rbadge{flex-direction:column;text-align:center}.ob{padding:0 12px}.cg{grid-template-columns:1fr}}
</style>
</head>
<body>
<nav>
  <div class="ni">🌿</div>
  <span class="nb">Wise Hub 華思匯</span>
  <span class="ns">Inclusive Job Design Tool</span>
</nav>
<div id="pb"><div id="pf"></div></div>

<!-- HERO -->
<div id="s0" class="screen active">
  <div class="hbadge">🤝 Powered by Wise Hub 華思匯</div>
  <h1 class="htitle">Design <span>inclusive jobs</span><br>that work for your business</h1>
  <p class="hsub">Answer a few questions about your SME. We'll generate a custom workflow redesign, SEN-ready job roles, and Hong Kong funding notes — in under 5 minutes.</p>
  <div class="hpills">
    <div class="pill">🔍 Workflow analysis</div>
    <div class="pill">🛠️ Role design</div>
    <div class="pill">🤝 SEN youth matching</div>
    <div class="pill">💰 HK Funding guidance</div>
  </div>
  <button class="btnp" onclick="goto(1)">Start Free Assessment →</button>
  <p class="hnote">Takes about 5 minutes · No sign-up required</p>
</div>

<!-- STEP 1 -->
<div id="s1" class="screen">
  <div class="fw">
    <div id="si1" class="si"></div>
    <div class="fc">
      <h2>Tell us about your business</h2>
      <p class="sub">This helps us understand your context and identify realistic workflow opportunities.</p>
      <div class="fld" id="fb">
        <label>Business name <span class="req">*</span></label>
        <input type="text" id="bname" placeholder="e.g. Green Cup Café"/>
        <div class="em">Please enter your business name.</div>
      </div>
      <div class="fld" id="fsec">
        <label>Which sector best describes your business? <span class="req">*</span></label>
        <div class="rg" id="sg">
          <label class="ri"><input type="radio" name="sector" value="retail"><div class="rdot"></div><span class="rl">🛍️ Retail / Small E-Commerce</span></label>
          <label class="ri"><input type="radio" name="sector" value="fnb"><div class="rdot"></div><span class="rl">☕ F&amp;B — Café, Restaurant, Catering</span></label>
          <label class="ri"><input type="radio" name="sector" value="hospitality"><div class="rdot"></div><span class="rl">🏨 Hospitality / Tourism / Guesthouse</span></label>
          <label class="ri"><input type="radio" name="sector" value="wellness"><div class="rdot"></div><span class="rl">💆 Personal Services — Salon, Spa, Clinic</span></label>
          <label class="ri"><input type="radio" name="sector" value="other"><div class="rdot"></div><span class="rl">🏢 Other service business</span></label>
        </div>
        <div class="em">Please select a sector.</div>
      </div>
      <div class="fld" id="fsc">
        <label>Team size? <span class="req">*</span></label>
        <select id="sc">
          <option value="">Select…</option>
          <option value="micro">1–3 (just me or micro team)</option>
          <option value="small">4–10 (small team)</option>
          <option value="medium">11–30 (medium SME)</option>
          <option value="larger">30+ (larger SME)</option>
        </select>
        <div class="em">Please select your team size.</div>
      </div>
      <div class="fld" id="fch">
        <label>How do most customers reach you? <span class="req">*</span> <small style="font-weight:400;color:var(--slate-mid)">(all that apply)</small></label>
        <div class="cg" id="chg">
          <label class="ci"><input type="checkbox" value="walkin"><div class="cb"></div><span class="cl">🚶 Walk-in / in person</span></label>
          <label class="ci"><input type="checkbox" value="phone"><div class="cb"></div><span class="cl">📞 Phone calls</span></label>
          <label class="ci"><input type="checkbox" value="whatsapp"><div class="cb"></div><span class="cl">💬 WhatsApp / chat</span></label>
          <label class="ci"><input type="checkbox" value="social"><div class="cb"></div><span class="cl">📱 Social media DMs</span></label>
          <label class="ci"><input type="checkbox" value="online"><div class="cb"></div><span class="cl">🌐 Online store / HKTVmall</span></label>
          <label class="ci"><input type="checkbox" value="email"><div class="cb"></div><span class="cl">📧 Email</span></label>
        </div>
        <div class="em">Please select at least one channel.</div>
      </div>
    </div>
    <div class="fn">
      <button class="btnb" onclick="goto(0)">← Home</button>
      <button class="btnn" onclick="next(1)">Next: Pain Points →</button>
    </div>
  </div>
</div>

<!-- STEP 2 -->
<div id="s2" class="screen">
  <div class="fw">
    <div id="si2" class="si"></div>
    <div class="fc">
      <h2>What's slowing you down?</h2>
      <p class="sub">Select every task that is repetitive, frequently dropped, or eating your team's time.</p>
      <div class="fld" id="fp">
        <label>Which pain points apply? <span class="req">*</span> <small style="font-weight:400;color:var(--slate-mid)">(all that apply)</small></label>
        <div class="cg" id="pg">
          <label class="ci"><input type="checkbox" value="enquiries"><div class="cb"></div><span class="cl">💬 Customer enquiries pile up or go unanswered</span></label>
          <label class="ci"><input type="checkbox" value="bookings"><div class="cb"></div><span class="cl">📅 Booking / reservation management is manual</span></label>
          <label class="ci"><input type="checkbox" value="followup"><div class="cb"></div><span class="cl">📨 Follow-ups and reminders get missed</span></label>
          <label class="ci"><input type="checkbox" value="dataentry"><div class="cb"></div><span class="cl">📋 Data entry and records are always behind</span></label>
          <label class="ci"><input type="checkbox" value="reviews"><div class="cb"></div><span class="cl">⭐ Reviews and feedback not monitored</span></label>
          <label class="ci"><input type="checkbox" value="social_mgmt"><div class="cb"></div><span class="cl">📱 Social media comments go unmanaged</span></label>
          <label class="ci"><input type="checkbox" value="reporting"><div class="cb"></div><span class="cl">📊 Daily sales reporting is inconsistent</span></label>
          <label class="ci"><input type="checkbox" value="ordering"><div class="cb"></div><span class="cl">🛒 Order tracking and updates are manual</span></label>
        </div>
        <div class="em">Please select at least one pain point.</div>
      </div>
      <div class="fld">
        <label>Anything else? <small style="font-weight:400;color:var(--slate-mid)">(optional)</small></label>
        <textarea id="ctx" placeholder="e.g. We lose bookings on weekends. Staff turnover is high. We use paper records…"></textarea>
      </div>
    </div>
    <div class="fn">
      <button class="btnb" onclick="goto(1)">← Back</button>
      <button class="btnn" onclick="next(2)">Next: Readiness Check →</button>
    </div>
  </div>
</div>

<!-- STEP 3 -->
<div id="s3" class="screen">
  <div class="fw">
    <div id="si3" class="si"></div>
    <div class="fc">
      <h2>Workplace readiness check</h2>
      <p class="sub">Tells us how prepared your business is to host an inclusive role today. Be honest — it helps us give the most useful recommendations.</p>
      <div id="rdg" style="display:flex;flex-direction:column;gap:10px"></div>
    </div>
    <div class="fn">
      <button class="btnb" onclick="goto(2)">← Back</button>
      <button class="btnn" onclick="next(3)">Next: Role Appetite →</button>
    </div>
  </div>
</div>

<!-- STEP 4 -->
<div id="s4" class="screen">
  <div class="fw">
    <div id="si4" class="si"></div>
    <div class="fc">
      <h2>What kind of role works for you?</h2>
      <p class="sub">Help us tailor the recommendation to what is realistic for your business right now.</p>
      <div class="fld" id="fpt">
        <label>Open to starting with a part-time role (3–4 days, 4–6 hrs/day)? <span class="req">*</span></label>
        <div class="rg" id="ptg">
          <label class="ri"><input type="radio" name="pt" value="yes"><div class="rdot"></div><span class="rl">✅ Yes — happy to start part-time</span></label>
          <label class="ri"><input type="radio" name="pt" value="fullonly"><div class="rdot"></div><span class="rl">🔄 Prefer full-time from the start</span></label>
          <label class="ri"><input type="radio" name="pt" value="unsure"><div class="rdot"></div><span class="rl">🤔 Not sure yet — open to advice</span></label>
        </div>
        <div class="em">Please select an option.</div>
      </div>
      <div class="fld" id="frm">
        <label>Work arrangement preference? <span class="req">*</span></label>
        <div class="rg" id="rmg">
          <label class="ri"><input type="radio" name="remote" value="remote"><div class="rdot"></div><span class="rl">🏠 Remote — agent works from home</span></label>
          <label class="ri"><input type="radio" name="remote" value="hybrid"><div class="rdot"></div><span class="rl">🔀 Hybrid — mix of on-site and remote</span></label>
          <label class="ri"><input type="radio" name="remote" value="onsite"><div class="rdot"></div><span class="rl">🏢 On-site — must be at our location</span></label>
        </div>
        <div class="em">Please select an arrangement.</div>
      </div>
      <div class="fld" id="fhx">
        <label>Have you hired or considered hiring SEN youth before? <span class="req">*</span></label>
        <div class="rg" id="hxg">
          <label class="ri"><input type="radio" name="hx" value="yes"><div class="rdot"></div><span class="rl">✅ Yes — we have experience with inclusive hiring</span></label>
          <label class="ri"><input type="radio" name="hx" value="considered"><div class="rdot"></div><span class="rl">💭 We have considered it but not started</span></label>
          <label class="ri"><input type="radio" name="hx" value="new"><div class="rdot"></div><span class="rl">🆕 New to this — first time exploring</span></label>
        </div>
        <div class="em">Please select an option.</div>
      </div>