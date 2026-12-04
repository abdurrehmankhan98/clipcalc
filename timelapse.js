/* One complete capture interval is budgeted per frame. */
function calculateTimelapse(mode, interval, fps, duration) {
  if (![interval, fps, duration].every(n => Number.isFinite(n) && n > 0)) return null;
  const frames = mode === 'target' ? Math.ceil(duration * fps) : Math.floor(duration * 60 / interval);
  const shootingSeconds = mode === 'target' ? frames * interval : duration * 60;
  const videoSeconds = frames / fps;
  if (!Number.isSafeInteger(frames) || !Number.isFinite(shootingSeconds) || !Number.isFinite(videoSeconds)) return null;
  return { frames, shootingSeconds, videoSeconds, speed: interval * fps };
}
if (typeof module !== 'undefined') module.exports = { calculateTimelapse };
if (typeof document !== 'undefined') {
  const get = id => document.getElementById(id);
  const mode = get('mode'), duration = get('duration'), out = get('out');
  const format = n => n.toLocaleString(undefined, { maximumFractionDigits: 3 });
  function update() {
    let valid = true;
    for (const id of ['interval', 'fps', 'duration']) {
      const input = get(id);
      const bad = input.value.trim() === '' || !Number.isFinite(input.valueAsNumber) || input.valueAsNumber <= 0;
      input.setAttribute('aria-invalid', String(bad));
      get(id + '-error').textContent = bad ? 'Enter a number greater than zero.' : '';
      valid = valid && !bad;
    }
    const result = valid && calculateTimelapse(mode.value, get('interval').valueAsNumber, get('fps').valueAsNumber, duration.valueAsNumber);
    if (!result) { out.textContent = valid ? 'These values are too large to calculate reliably.' : 'Check the highlighted fields.'; return; }
    if (!result.frames) { out.textContent = 'No complete frames fit. Increase the shooting time or shorten the interval.'; return; }
    out.replaceChildren();
    const headline = document.createElement('span');
    headline.className = 'big';
    headline.textContent = mode.value === 'target' ? `${format(result.shootingSeconds / 60)} minutes shooting` : `${format(result.videoSeconds)} seconds of video`;
    out.append(headline, `${format(result.frames)} frames · ${format(result.speed)}× real-time speed · ${format(result.videoSeconds)} seconds playback`);
  }
  mode.addEventListener('change', () => {
    get('duration-name').textContent = mode.value === 'target' ? 'Target video length (seconds)' : 'Shooting time (minutes)';
    duration.value = mode.value === 'target' ? '30' : '60';
    update();
  });
  document.querySelectorAll('#timelapse input').forEach(input => input.addEventListener('input', update));
  update();
}
