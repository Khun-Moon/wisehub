#!/bin/bash
OUT_RAW="/root/.openclaw/workspace/wisehub-prototype/demo_raw.webm"
OUT_FINAL="/root/.openclaw/workspace/wisehub-prototype/wisehub-demo-final.mp4"
MUSIC="/root/.openclaw/workspace/wisehub-prototype/music.mp3"

agent-browser open http://localhost:8787/index.html
sleep 2

agent-browser record start "$OUT_RAW"

# === HERO (4s) ===
sleep 3

# Click Start Free Assessment
agent-browser find role button click --name "Start Free Assessment →"
sleep 1.5

# === STEP 1: Business Basics (8s) ===
agent-browser eval "document.getElementById('bname').value='Green Table Café'; document.getElementById('bname').dispatchEvent(new Event('input'));"
sleep 0.8

agent-browser eval "document.querySelector('[name=\"sector\"][value=\"fnb\"]').closest('label').click();"
sleep 0.6

agent-browser eval "document.getElementById('teamsize').value='small'; document.getElementById('teamsize').dispatchEvent(new Event('change'));"
sleep 0.6

agent-browser eval "toggleCheck(document.querySelector('[name=\"channels\"][value=\"walkin\"]').closest('label'));"
sleep 0.4
agent-browser eval "toggleCheck(document.querySelector('[name=\"channels\"][value=\"whatsapp\"]').closest('label'));"
sleep 0.4
agent-browser eval "toggleCheck(document.querySelector('[name=\"channels\"][value=\"online\"]').closest('label'));"
sleep 0.6

agent-browser eval "validateStep1();"
sleep 1.2

# === STEP 2: Pain Points (6s) ===
agent-browser eval "toggleCheck(document.querySelector('[name=\"pain\"][value=\"enquiries\"]').closest('label'));"
sleep 0.5
agent-browser eval "toggleCheck(document.querySelector('[name=\"pain\"][value=\"bookings\"]').closest('label'));"
sleep 0.5
agent-browser eval "toggleCheck(document.querySelector('[name=\"pain\"][value=\"followup\"]').closest('label'));"
sleep 0.5
agent-browser eval "validateStep2();"
sleep 1.2

# === STEP 3: Readiness Check (6s) ===
agent-browser eval "setReady(0,'ready',document.querySelector('#ri0 .rb'));"
sleep 0.4
agent-browser eval "setReady(1,'ready',document.querySelector('#ri1 .rb'));"
sleep 0.4
agent-browser eval "setReady(2,'ready',document.querySelector('#ri2 .rb'));"
sleep 0.4
agent-browser eval "setReady(3,'partial',document.querySelectorAll('#ri3 .rb')[1]);"
sleep 0.4
agent-browser eval "setReady(4,'ready',document.querySelector('#ri4 .rb'));"
sleep 0.4
agent-browser eval "setReady(5,'ready',document.querySelector('#ri5 .rb'));"
sleep 0.5
agent-browser eval "validateStep3();"
sleep 1.2

# === STEP 4: Role Appetite (5s) ===
agent-browser eval "document.querySelector('[name=\"parttime\"][value=\"yes\"]').closest('label').click();"
sleep 0.5
agent-browser eval "document.querySelector('[name=\"arrangement\"][value=\"onsite\"]').closest('label').click();"
sleep 0.5
agent-browser eval "document.querySelector('[name=\"senexp\"][value=\"new\"]').closest('label').click();"
sleep 0.5
agent-browser eval "document.querySelector('[name=\"funding\"][value=\"heard\"]').closest('label').click();"
sleep 0.5
agent-browser eval "validateStep4();"
sleep 0.8

# === LOADING (3s) ===
sleep 3.5

# === REPORT — scroll through (10s) ===
sleep 1.5
agent-browser mouse wheel 500 && sleep 0.9
agent-browser mouse wheel 500 && sleep 0.9
agent-browser mouse wheel 500 && sleep 0.9
agent-browser mouse wheel 500 && sleep 0.9
agent-browser mouse wheel 500 && sleep 0.9
agent-browser mouse wheel 600 && sleep 0.9
agent-browser mouse wheel 600 && sleep 0.9
agent-browser mouse wheel 600 && sleep 0.9

# === SUBMIT FORM (5s) ===
sleep 1
agent-browser eval "document.getElementById('sub-name').value='Sarah Chan';"
sleep 0.6
agent-browser eval "document.getElementById('sub-email').value='sarah@greentable.hk';"
sleep 0.6
agent-browser eval "document.getElementById('sub-phone').value='+852 9123 4567';"
sleep 0.6
agent-browser eval "document.querySelector('.btn-submit').click();"
sleep 2.5

agent-browser record stop

echo "Raw recording done"
ffmpeg -i "$OUT_RAW" 2>&1 | grep Duration

# === STRETCH TO 40s + ADD MUSIC ===
echo "Processing with ffmpeg..."
ffmpeg -y \
  -i "$OUT_RAW" \
  -i "$MUSIC" \
  -vf "setpts=PTS,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,fps=30" \
  -c:v libx264 -preset slow -crf 20 \
  -c:a aac -b:a 128k \
  -af "afade=t=in:st=0:d=1,afade=t=out:st=38:d=2,volume=0.4" \
  -shortest \
  -movflags +faststart \
  "$OUT_FINAL" 2>&1 | tail -8

echo "Final video:"
ffmpeg -i "$OUT_FINAL" 2>&1 | grep -E "Duration|Stream"
ls -lh "$OUT_FINAL"
