#!/bin/bash
# 40-second WiseHub demo recording
OUT="/root/.openclaw/workspace/wisehub-prototype/demo40.webm"

agent-browser open http://localhost:8787/index.html
sleep 2

agent-browser record start "$OUT"
sleep 2  # hero visible

# Click demo button
agent-browser eval "document.querySelector('.btn-demo').click()"
sleep 4  # loading animation plays

# Report top visible - pause
sleep 2

# Scroll through report
for i in $(seq 1 10); do
  agent-browser mouse wheel 500
  sleep 1.2
done

# Pause on CTA section
sleep 2

# Fill submit form with typing feel
agent-browser eval "document.getElementById('sub-name').value='Sarah Chan'"
sleep 0.6
agent-browser eval "document.getElementById('sub-email').value='sarah@greentable.hk'"
sleep 0.6
agent-browser eval "document.getElementById('sub-phone').value='+852 9123 4567'"
sleep 0.8

# Click submit
agent-browser eval "document.querySelector('.btn-submit').click()"
sleep 3  # show success state

agent-browser record stop

echo "Done!"
ffmpeg -i "$OUT" 2>&1 | grep Duration
ls -lh "$OUT"
