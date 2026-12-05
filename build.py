#!/usr/bin/env python3
"""ClipCalc static site generator.

Edit the CONFIG block, then run:  python3 build.py
Output goes to ./dist  -> upload that folder to Cloudflare Pages / Netlify / GitHub Pages.
"""
import json, os, shutil, datetime, html

# ------------------------------------------------------------------ CONFIG
SITE_NAME = "ClipCalc"
SITE_URL = "https://www.clipcalc.com"          # <- change to the domain you buy (no trailing slash)
TAGLINE = "Free calculators and converters for video creators"
CONTACT_EMAIL = "hello@clipcalc.com"       # <- change to a real inbox you check
OWNER_NAME = "Abdur Rehman"
ADSENSE_CLIENT = ""                         # <- after you sign up, paste e.g. "ca-pub-1234567890123456"
# --------------------------------------------------------------------------

TODAY = datetime.date.today().isoformat()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
pages = []  # (path, title, description, body_html, extra_head, kind)


def page(path, title, desc, body, kind="page", schema=None, script=""):
    pages.append(dict(path=path, title=title, desc=desc, body=body, kind=kind, schema=schema, script=script))


TOOLS = [
    ("time-lapse-calculator", "Time-lapse Calculator", "Calculate frame count, finished video length and shooting time from your capture interval."),
    ("video-file-size-calculator", "Video File Size Calculator", "Work out how big a video file will be from its bitrate and length."),
    ("video-bitrate-calculator", "Video Bitrate Calculator", "Find the bitrate that makes a video hit a target file size."),
    ("aspect-ratio-calculator", "Aspect Ratio Calculator", "Simplify a resolution to its ratio and resize without stretching."),
    ("srt-to-vtt-converter", "SRT ⇄ VTT Subtitle Converter", "Convert subtitle files between SRT and WebVTT in your browser."),
    ("subtitle-time-shifter", "Subtitle Time Shifter", "Move every subtitle earlier or later to fix out-of-sync captions."),
    ("timecode-frames-calculator", "Timecode ⇄ Frames Calculator", "Convert timecode to frame counts and back at any frame rate."),
    ("script-duration-calculator", "Script Duration Calculator", "Estimate how long a script or voiceover will run when read aloud."),
    ("video-storage-calculator", "Video Storage Calculator", "See how many hours of footage fit on a drive or SD card at your bitrate."),
    ("slow-motion-calculator", "Slow Motion & Frame Rate Calculator", "Work out slow-motion speed and final clip length from shooting and playback frame rates."),
    ("youtube-chapters-checker", "YouTube Chapters Checker & Formatter", "Check and tidy video chapter timestamps before pasting them into your description."),
    ("subtitle-reading-speed-checker", "Subtitle Reading Speed Checker", "Find subtitle cues that are too fast to read or have lines that are too long."),
    ("audio-file-size-calculator", "Audio File Size Calculator", "Estimate the size of MP3, AAC or uncompressed WAV audio files."),
]
GUIDES = [
    ("how-to-calculate-video-file-size", "How to Calculate Video File Size (Formula + Examples)", "The one formula behind every video file size, with worked examples and the mistakes that throw estimates off."),
    ("voiceover-script-length-guide", "How Long Is My Script? Words-per-Minute Guide for Voiceovers", "How many words fit in a 30-second Short, a 60-second Reel or a 10-minute video, and how to time AI voiceovers."),
    ("srt-vs-vtt", "SRT vs VTT: What's the Difference and Which Should You Use?", "The practical differences between SRT and WebVTT subtitle files, and when each one is the right choice."),
]


def rel(depth):
    return "../" * depth if depth else "./"


def layout(p):
    depth = p["path"].count("/")
    r = "/" if p["path"] == "404.html" else rel(depth)
    canonical = SITE_URL + "/" + (p["path"].replace("index.html", ""))
    ads = ""
    if ADSENSE_CLIENT:
        ads = f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'
    schema = f'<script type="application/ld+json">{json.dumps(p["schema"])}</script>' if p["schema"] else ""
    title = p["title"] if p["path"] == "index.html" else f'{p["title"]} | {SITE_NAME}'
    year = datetime.date.today().year
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#e8553d">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(p['desc'])}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{html.escape(p['title'])}">
<meta property="og:description" content="{html.escape(p['desc'])}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:type" content="{'article' if p['kind']=='guide' else 'website'}">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{r}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{r}apple-touch-icon.png">
<meta property="og:image" content="{SITE_URL}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{r}style.css">
{schema}
{ads}
</head>
<body>
<header class="site-header"><div class="wrap">
  <a class="logo" href="{r}"><svg class="logo-mark" viewBox="0 0 64 64" width="28" height="28" aria-hidden="true">
  <rect width="64" height="64" rx="15" fill="#e8553d"/>
  <path d="M15 18.5c0-2.3 2.5-3.7 4.5-2.6l18.2 10.9c1.9 1.2 1.9 4 0 5.1L19.5 42.8c-2 1.2-4.5-.3-4.5-2.6z" fill="#fff"/>
  <rect x="40" y="25" width="11" height="4.6" rx="2.3" fill="#fff"/>
  <rect x="40" y="35" width="11" height="4.6" rx="2.3" fill="#fff"/>
</svg>Clip<span>Calc</span></a>
  <nav><a href="{r}tools/">Tools</a><a href="{r}guides/">Guides</a><a href="{r}about/">About</a></nav>
</div></header>
<main class="wrap">
{p['body']}
</main>
<footer class="site-footer"><div class="wrap">
  <p><strong>{SITE_NAME}</strong> — {TAGLINE}. Everything runs in your browser; your files are never uploaded.</p>
  <p><a href="{r}about/">About</a> · <a href="{r}contact/">Contact</a> · <a href="{r}privacy-policy/">Privacy Policy</a> · <a href="{r}terms/">Terms</a></p>
  <p>Made by <a href="https://vidzcutproductions.com" rel="noopener">VidzCut Productions</a></p>
  <p class="muted">© {year} {SITE_NAME} ({SITE_URL.replace('https://','')}). Not affiliated with the ClipCalc iOS app.</p>
</div></footer>
{p['script']}
</body>
</html>
"""


def tool_schema(slug, name, desc):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc,
            "url": f"{SITE_URL}/tools/{slug}/", "applicationCategory": "MultimediaApplication",
            "operatingSystem": "Any (web browser)", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


def guide_schema(slug, title, desc):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
            "url": f"{SITE_URL}/guides/{slug}/", "datePublished": TODAY, "dateModified": TODAY,
            "author": {"@type": "Person", "name": OWNER_NAME, "url": f"{SITE_URL}/about/"},
            "publisher": {"@type": "Organization", "name": SITE_NAME, "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/logo-512.png"}}}


def related(exclude, r="../../"):
    items = "".join(f'<li><a href="{r}tools/{s}/">{n}</a></li>' for s, n, _ in TOOLS if s != exclude)
    return f'<aside class="related"><h2>More free tools</h2><ul>{items}</ul></aside>'


DUR = """<div class="row3">
<label>Hours<input type="number" id="h" min="0" value="0"></label>
<label>Minutes<input type="number" id="m" min="0" value="10"></label>
<label>Seconds<input type="number" id="s" min="0" value="0"></label></div>"""
DUR_JS = "function secs(){return (+h.value||0)*3600+(+m.value||0)*60+(+s.value||0)}"

# ======================================================== TOOLS
t = {}
t["video-file-size-calculator"] = (f"""
<h1>Video File Size Calculator</h1>
<p class="lead">Enter your export bitrate and the video's length to see how big the file will be — before you spend ten minutes rendering it.</p>
<div class="tool">
<div class="row2">
<label>Video bitrate (Mbps)<input type="number" id="vb" min="0" step="0.1" value="8"></label>
<label>Audio bitrate (kbps)<input type="number" id="ab" min="0" step="1" value="192"></label></div>
{DUR}
<div class="result" id="out"></div>
</div>
<h2>How the calculation works</h2>
<p>A bitrate is simply how many bits the file uses for each second of video. Multiply it by the duration and you have the total number of bits; divide by 8 to get bytes.</p>
<p class="formula">File size (MB) = (video kbps + audio kbps) × seconds ÷ 8 ÷ 1000</p>
<p>Example: a 10-minute video at 8 Mbps (8,000 kbps) with 192 kbps audio is (8,000 + 192) × 600 ÷ 8 ÷ 1000 ≈ <strong>614 MB</strong>.</p>
<h2>Why your real file may differ</h2>
<ul>
<li><strong>Variable bitrate (VBR):</strong> most exports use VBR, so simple scenes come in smaller and busy scenes larger. Treat the result as the size at your <em>average</em> bitrate.</li>
<li><strong>Container overhead:</strong> MP4 and MOV add a little extra data, usually around 1–2%.</li>
<li><strong>MB vs MiB:</strong> Windows shows sizes in binary units (1 MiB = 1,048,576 bytes), so the same file looks about 5% smaller there. Both figures are shown above.</li>
</ul>
<p>Need to hit an upload limit instead? Use the <a href="../video-bitrate-calculator/">video bitrate calculator</a> to work backwards from a target size. For the full explanation, read <a href="../../guides/how-to-calculate-video-file-size/">how to calculate video file size</a>.</p>
{related("video-file-size-calculator")}
""", f"""<script>
{DUR_JS}
function fmt(n,d=1){{return n.toLocaleString(undefined,{{maximumFractionDigits:d}})}}
function calc(){{if([vb,ab,h,m,s].some(e=>!Number.isFinite(+e.value)||+e.value<0)){{out.textContent='Bitrates and duration must be non-negative.';return}}const k=(+vb.value||0)*1000+(+ab.value||0),t=secs(),bytes=k*1000*t/8;
out.innerHTML=t<=0?'Enter a duration.':`<span class="big">${{fmt(bytes/1e6)}} MB</span> ${{fmt(bytes/1e9,2)}} GB · ${{fmt(bytes/1048576)}} MiB (as shown in Windows)<br><small>Total bitrate ${{fmt(k,0)}} kbps over ${{fmt(t,0)}} seconds</small>`}}
document.querySelectorAll('input').forEach(i=>i.addEventListener('input',calc));calc();
</script>""")

t["video-bitrate-calculator"] = (f"""
<h1>Video Bitrate Calculator</h1>
<p class="lead">Need a video under 25 MB for email, 100 MB for a client portal or 2 GB for a platform limit? Enter the target size and length and get the bitrate to export at.</p>
<div class="tool">
<div class="row3">
<label>Target size<input type="number" id="ts" min="0" step="0.1" value="100"></label>
<label>Unit<select id="tu"><option value="1">MB</option><option value="1000">GB</option></select></label>
<label>Audio bitrate (kbps)<input type="number" id="ab" min="0" value="128"></label></div>
{DUR}
<label>Safety margin for container overhead (%)<input type="number" id="ov" min="0" max="99.99" step="any" aria-describedby="ov-error" value="3"></label>
<p id="ov-error" role="alert"></p><div class="result" id="out"></div>
</div>
<h2>How it works</h2>
<p class="formula">Video kbps = (target MB × 8000 ÷ seconds) − audio kbps</p>
<p>The calculator converts your target size into a total bit budget, spreads it across the duration, then subtracts the audio. The safety margin trims a few percent so container overhead and encoder variation don't push you over the limit.</p>
<h2>What bitrate fits a 50 MB video?</h2>
<p>For a three-minute video with 128 kbps audio, 50 MB allows about <strong>2,094 kbps of video</strong> before a safety margin: 50 × 8000 ÷ 180 − 128. With the calculator's 3% margin, use about <strong>2,028 kbps</strong>. Enter your own duration above; the same size limit gives a different bitrate for every length.</p>
<h2>Tips for hitting a size limit</h2>
<ul>
<li>Use <strong>two-pass encoding</strong> (or a "target bitrate" mode) when you need to land precisely on a size. Single-pass VBR can overshoot.</li>
<li>If the bitrate comes out very low, <strong>drop the resolution</strong> — 720p at 2 Mbps usually looks better than 1080p at 2 Mbps.</li>
<li>Talking-head and screen-recording videos compress well; fast motion and grain need more bits.</li>
<li>Audio at 128 kbps AAC is fine for speech; music-heavy videos benefit from 192–256 kbps.</li>
</ul>
<p>Going the other way? The <a href="../video-file-size-calculator/">video file size calculator</a> predicts size from bitrate.</p>
{related("video-bitrate-calculator")}
""", f"""<script>
{DUR_JS}
function fmt(n,d=0){{return n.toLocaleString(undefined,{{maximumFractionDigits:d}})}}
function calc(){{const error=document.getElementById('ov-error');const invalid=!Number.isFinite(+ov.value)||+ov.value<0||+ov.value>=100;error.textContent=invalid?'Safety margin must be at least 0% and below 100%.':'';ov.setAttribute('aria-invalid',String(invalid));if(invalid){{out.textContent='';return}}const mb=(+ts.value||0)*(+tu.value)*(1-(+ov.value||0)/100),t=secs();
if(t<=0){{out.textContent='Enter a duration.';return}}
const total=mb*8000/t,v=total-(+ab.value||0);
out.innerHTML=v<=0?'Target is too small for that length even before video — lower the audio bitrate or raise the size.':
`<span class="big">${{fmt(v)}} kbps</span> video bitrate (${{fmt(v/1000,2)}} Mbps)<br><small>Total budget ${{fmt(total)}} kbps · ${{fmt(t)}} s · usable size ${{fmt(mb,1)}} MB</small>`}}
document.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',calc));calc();
</script>""")

t["aspect-ratio-calculator"] = ("""
<h1>Aspect Ratio Calculator</h1>
<p class="lead">Find the ratio of any resolution, or resize to a new width or height without stretching your video or image.</p>
<div class="tool">
<h3>1. What ratio is this?</h3>
<div class="row2"><label>Width (px)<input type="number" id="w1" value="1920"></label><label>Height (px)<input type="number" id="h1" value="1080"></label></div>
<div class="result" id="r1"></div>
<h3>2. Resize keeping the ratio</h3>
<div class="presets" id="pre"></div>
<div class="row2"><label>Ratio width<input type="number" id="rw" value="16"></label><label>Ratio height<input type="number" id="rh" value="9"></label></div>
<div class="row2"><label>New width (px)<input type="number" id="nw" value="1280"></label><label>New height (px)<input type="number" id="nh"></label></div>
<div class="result" id="r2"></div>
</div>
<h2>Common aspect ratios for video</h2>
<table><tr><th>Ratio</th><th>Typical use</th><th>Example resolutions</th></tr>
<tr><td>16:9</td><td>YouTube, TV, most landscape video</td><td>1280×720, 1920×1080, 3840×2160</td></tr>
<tr><td>9:16</td><td>Vertical short-form video (Shorts, Reels, TikTok)</td><td>1080×1920</td></tr>
<tr><td>1:1</td><td>Square feed posts</td><td>1080×1080</td></tr>
<tr><td>4:5</td><td>Portrait feed posts</td><td>1080×1350</td></tr>
<tr><td>4:3</td><td>Older TV and some cameras</td><td>1440×1080</td></tr>
<tr><td>21:9</td><td>Ultrawide / cinematic look</td><td>2560×1080</td></tr></table>
<h2>How it works</h2>
<p>To simplify a resolution, the calculator divides width and height by their greatest common divisor — 1920×1080 shares a divisor of 120, giving 16:9. To resize, it keeps width ÷ height constant: new height = new width × ratio height ÷ ratio width. Results are rounded to the nearest <strong>even</strong> number as well, because most video encoders (H.264 with 4:2:0 colour) require even dimensions.</p>
<p>Some resolutions don't reduce to a neat ratio (1366×768 simplifies to 683:384). The calculator also shows the decimal ratio, which is easier to compare.</p>
""" + related("aspect-ratio-calculator"), """<script>
const P=[[16,9],[9,16],[1,1],[4,5],[4,3],[21,9]];
P.forEach(([a,b])=>{const x=document.createElement('button');x.textContent=a+':'+b;x.onclick=()=>{rw.value=a;rh.value=b;r2c('w')};pre.appendChild(x)});
const g=(a,b)=>b?g(b,a%b):a, ev=n=>Math.round(n/2)*2;
function r1c(){const w=Math.round(+w1.value),h=Math.round(+h1.value);if(!(w>0&&h>0)){r1.textContent='Enter width and height.';return}
const d=g(w,h);r1.innerHTML=`<span class="big">${w/d}:${h/d}</span> decimal ${(w/h).toFixed(4)} : 1`}
let last='w';
function r2c(src){last=src||last;const a=+rw.value,b=+rh.value;if(!(a>0&&b>0)){r2.textContent='Enter a ratio.';return}
if(last==='w'&&+nw.value>0){const v=nw.value*b/a;nh.value=Math.round(v);r2.innerHTML=`Height: <strong>${v.toFixed(2)} px</strong> · nearest even: <strong>${ev(v)}</strong>`}
else if(+nh.value>0){const v=nh.value*a/b;nw.value=Math.round(v);r2.innerHTML=`Width: <strong>${v.toFixed(2)} px</strong> · nearest even: <strong>${ev(v)}</strong>`}}
[w1,h1].forEach(i=>i.addEventListener('input',r1c));[rw,rh].forEach(i=>i.addEventListener('input',()=>r2c()));
nw.addEventListener('input',()=>r2c('w'));nh.addEventListener('input',()=>r2c('h'));r1c();r2c('w');
</script>""")

SRT_SAMPLE = """1
00:00:01,000 --> 00:00:03,500
Hello and welcome!

2
00:00:04,000 --> 00:00:06,000
Let's get started.
"""
FAST_CUE = """
3
00:00:06,500 --> 00:00:07,000
This line is much too long to read in half a second
"""
def subtitle_input(sample):
    return '<label>Paste subtitles or choose a file <input type="file" id="file" accept=".srt,.vtt,text/plain"></label>\n<textarea id="inp" rows="10" aria-label="Subtitle input" placeholder="Paste SRT or VTT subtitles here">' + html.escape(sample) + '</textarea>'

SUB_IO = subtitle_input(SRT_SAMPLE)
SUB_JS = """
function readFile(){const f=file.files[0];if(!f)return;const r=new FileReader();r.onload=()=>{inp.value=r.result;window.fname=f.name;go()};r.readAsText(f)}
file.addEventListener('change',readFile);
function download(text,name){const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/plain;charset=utf-8'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
const TS=/(\\d{1,2}:)?(\\d{1,2}):(\\d{2})[,.](\\d{1,3})/g;
function toMs(hh,mm,ss,ms){return ((+(hh||'0:').slice(0,-1))*3600+ +mm*60+ +ss)*1000+ +ms.padEnd(3,'0')}
function fromMs(t,sep){t=Math.max(0,Math.round(t));const p=(n,l=2)=>String(n).padStart(l,'0');
return p(Math.floor(t/3600000))+':'+p(Math.floor(t/60000)%60)+':'+p(Math.floor(t/1000)%60)+sep+p(t%1000,3)}
function cueTimes(line){const parts=line.split('-->');if(parts.length!==2)return null;const values=parts.map(part=>{const token=part.trim().split(/\\s+/)[0];TS.lastIndex=0;const q=TS.exec(token);if(!q||q[0]!==token||+q[2]>59||+q[3]>59)return null;return toMs(q[1],q[2],q[3],q[4])});return values.includes(null)?null:values}
function blocks(txt){return txt.replace(/\\r/g,'').replace(/^\\uFEFF/,'').replace(/^WEBVTT[^\\n]*\\n/,'').trim().split(/\\n\\s*\\n/)}
"""

t["srt-to-vtt-converter"] = (f"""
<h1>SRT ⇄ VTT Subtitle Converter</h1>
<p class="lead">Convert SubRip (.srt) captions to WebVTT (.vtt) for web players, or VTT back to SRT for editors and upload forms. Conversion happens on your device — nothing is uploaded.</p>
<div class="tool">
{SUB_IO}
<div class="row2"><label>Convert to<select id="mode"><option value="vtt">WebVTT (.vtt)</option><option value="srt">SubRip (.srt)</option></select></label>
<div class="btns"><button id="dl" class="primary">Download file</button><button id="cp">Copy</button><button id="clear">Clear</button></div></div>
<textarea id="outp" rows="10" readonly></textarea>
<p class="muted" id="info"></p>
</div>
<h2>What the converter changes</h2>
<ul>
<li><strong>SRT → VTT:</strong> adds the required <code>WEBVTT</code> header and swaps the comma before milliseconds for a period (<code>00:00:01,000</code> → <code>00:00:01.000</code>). Cue numbers are kept as cue identifiers, which VTT allows.</li>
<li><strong>VTT → SRT:</strong> removes the header and any <code>NOTE</code>/<code>STYLE</code> blocks, renumbers cues from 1, adds hours where VTT left them out, switches the period back to a comma and strips positioning settings like <code>align:start</code> that SRT doesn't support.</li>
</ul>
<p>Not sure which format you need? See <a href="../../guides/srt-vs-vtt/">SRT vs VTT explained</a>. Captions out of sync? Fix them with the <a href="../subtitle-time-shifter/">subtitle time shifter</a>.</p>
{related("srt-to-vtt-converter")}
""", f"""<script>{SUB_JS}
function go(){{dl.disabled=cp.disabled=true;const m=mode.value,src=inp.value;if(!src.trim()){{outp.value='';info.textContent='Paste SRT or VTT subtitles above, or choose a file, to convert them.';return}}
let n=0,invalid=0,res=[];
for(const b of blocks(src)){{const lines=b.split('\\n');if(/^(NOTE|STYLE|REGION)\\b/.test(lines[0]))continue;
const i=lines.findIndex(l=>l.includes('-->'));if(i<0)continue;const times=cueTimes(lines[i]);if(!times||times[1]<=times[0]){{invalid++;continue}}n++;
let [a,c]=lines[i].split('-->');const setting=c.trim().split(/\\s+/).slice(1).join(' ');
const conv=x=>{{TS.lastIndex=0;const q=TS.exec(x);return q?fromMs(toMs(q[1],q[2],q[3],q[4]),m==='vtt'?'.':','):x.trim()}};
const time=conv(a)+' --> '+conv(c.trim().split(/\\s+/)[0])+(m==='vtt'&&setting?' '+setting:'');
const text=lines.slice(i+1).join('\\n');
if(m==='vtt')res.push((i>0?lines[0]+'\\n':'')+time+'\\n'+text);else res.push(n+'\\n'+time+'\\n'+text.replace(/<\\/?(c|v|lang|ruby|rt)[^>]*>/g,''))}}
outp.value=(m==='vtt'?'WEBVTT\\n\\n':'')+res.join('\\n\\n')+'\\n';if(!n)outp.value='';dl.disabled=cp.disabled=!n;info.textContent=n?n+' cues converted.'+(invalid?' Warning: '+invalid+' invalid timing cue(s) omitted.':''):'No valid subtitle cues found. End time must be after start time.'}}
[inp,mode].forEach(e=>e.addEventListener('input',go));
dl.onclick=()=>{{const base=(window.fname||'subtitles').replace(/\\.(srt|vtt|txt)$/i,'');download(outp.value,base+'.'+mode.value)}};
cp.onclick=()=>navigator.clipboard.writeText(outp.value);
document.getElementById('clear').onclick=()=>{{inp.value='';file.value='';window.fname='';go();inp.focus()}};
go();
</script>""")

t["subtitle-time-shifter"] = (f"""
<h1>Subtitle Time Shifter</h1>
<p class="lead">Captions appearing too early or too late? Shift every timestamp in an SRT or VTT file by the same amount and download the fixed file.</p>
<div class="tool">
{SUB_IO}
<div class="row2"><label>Shift by (seconds, use minus for earlier)<input type="number" id="sh" step="0.1" value="1.5"></label>
<div class="btns"><button id="dl" class="primary">Download file</button><button id="cp">Copy</button><button id="clear">Clear</button></div></div>
<textarea id="outp" rows="10" readonly></textarea>
<p class="muted" id="info"></p>
</div>
<h2>How to find the right offset</h2>
<ol>
<li>Play the video and pause on the first spoken line.</li>
<li>Note the time the speech actually starts and the time the first subtitle is set to appear.</li>
<li>Enter the difference: positive if the subtitle should appear <em>later</em>, negative if it should appear <em>earlier</em>.</li>
</ol>
<p>Cues ending at or before zero are removed. A negative start is clamped to 00:00:00 when the cue still ends after zero. Invalid timing cues are omitted; the format (SRT or VTT) and caption text are preserved.</p>
<p>If the drift <em>grows</em> over the video — fine at the start, seconds off by the end — the subtitles were timed for a different frame rate, and a single shift won't fix it.</p>
{related("subtitle-time-shifter")}
""", f"""<script>{SUB_JS}
function go(){{const off=(+sh.value||0)*1000;let n=0,dropped=0;const res=[];
for(const b of blocks(inp.value)){{const lines=b.split('\\n'),i=lines.findIndex(l=>l.includes('-->'));if(i<0){{if(b.trim())res.push(b);continue}}const times=cueTimes(lines[i]);if(!times||times[1]<=times[0]||times[1]+off<=0){{dropped++;continue}}
const sep=lines[i].includes(',')?',':'.';lines[i]=lines[i].replace(new RegExp(TS.source,'g'),(all,hh,mm,ss,ms)=>fromMs(toMs(hh,mm,ss,ms)+off,sep));n++;if(sep===','&&i>0&&/^\\d+$/.test(lines[0]))lines[0]=String(n);res.push(lines.join('\\n'))}}
const vtt=inp.value.trim().startsWith('WEBVTT');outp.value=n?(vtt?'WEBVTT\\n\\n':'')+res.join('\\n\\n')+'\\n':'';dl.disabled=cp.disabled=!n;
info.textContent=inp.value.trim()?n+' cues shifted by '+(off/1000)+' s. '+dropped+' cues dropped (invalid timing or ending at/before zero).':'Paste subtitles above, or choose a file, then set the shift.'}}
[inp,sh].forEach(e=>e.addEventListener('input',go));
dl.onclick=()=>{{const nm=window.fname||(inp.value.trim().startsWith('WEBVTT')?'subtitles.vtt':'subtitles.srt');download(outp.value,nm.replace(/(\\.\\w+)$/,'-shifted$1'))}};
cp.onclick=()=>navigator.clipboard.writeText(outp.value);
document.getElementById('clear').onclick=()=>{{inp.value='';file.value='';window.fname='';go();inp.focus()}};
go();
</script>""")

t["timecode-frames-calculator"] = ("""
<h1>Timecode ⇄ Frames Calculator</h1>
<p class="lead">Convert an HH:MM:SS:FF timecode into a total frame count, or a frame count back into timecode, at any common frame rate.</p>
<div class="tool">
<label>Frame rate<select id="fps">
<option>23.976</option><option selected>24</option><option>25</option><option>29.97</option><option>30</option><option>50</option><option>59.94</option><option>60</option></select></label>
<div class="row2"><label>Timecode (HH:MM:SS:FF)<input id="tc" value="00:01:30:12"></label><label>Total frames<input type="number" id="fr" min="0"></label></div>
<div class="result" id="out"></div>
</div>
<h2>How it works</h2>
<p>Timecode counts whole frames per second using the <em>nominal</em> rate — 24 for 23.976, 30 for 29.97, 60 for 59.94. Total frames = ((hours × 3600 + minutes × 60 + seconds) × nominal fps) + frames.</p>
<p>The calculator also shows the real elapsed (clock) time. At 23.976, 29.97 and 59.94 fps, video runs 0.1% slower than its timecode, so an hour of non-drop timecode lasts about 3.6 seconds longer on the clock.</p>
<p class="note"><strong>Note:</strong> this tool uses <strong>non-drop-frame</strong> timecode (written with colons). Drop-frame timecode (written with a semicolon, e.g. 00:01:00;02) skips frame numbers to stay in step with the clock and isn't handled here.</p>
""" + related("timecode-frames-calculator"), """<script>
const nom=()=>Math.round(+fps.value);
function clock(f){const s=f/ +fps.value;const h=Math.floor(s/3600),m=Math.floor(s/60)%60,ss=(s%60).toFixed(3);return `${h}h ${m}m ${ss}s`}
function fromTC(){const p=tc.value.trim().split(/[:;.]/).map(Number);if(!/^\\d{2,}:\\d{2}:\\d{2}:\\d{2}$/.test(tc.value.trim())||p.length!==4||p.some(isNaN)){out.textContent='Use the format HH:MM:SS:FF';return}
const [h,m,s,f]=p,n=nom();if(p.some(x=>!Number.isInteger(x)||x<0)||m>59||s>59){out.textContent='Minutes and seconds must be 00–59; use non-negative whole components.';return}if(f>=n){out.textContent='Frames must be below '+n+' at this frame rate.';return}
const tot=((h*3600+m*60+s)*n)+f;fr.value=tot;show(tot)}
function fromFR(){const tot=Math.max(0,Math.floor(+fr.value||0)),n=nom(),p=x=>String(x).padStart(2,'0');
tc.value=`${p(Math.floor(tot/(n*3600)))}:${p(Math.floor(tot/(n*60))%60)}:${p(Math.floor(tot/n)%60)}:${p(tot%n)}`;show(tot)}
function show(t){out.innerHTML=`<span class="big">${t.toLocaleString()} frames</span> real time ${clock(t)} at ${fps.value} fps`}
tc.addEventListener('input',fromTC);fr.addEventListener('input',fromFR);fps.addEventListener('input',fromTC);fromTC();
</script>""")

t["script-duration-calculator"] = ("""
<h1>Script Duration Calculator</h1>
<p class="lead">Paste a script to see how long it will take to read aloud — or enter a target length to see how many words you can fit. Useful for YouTube scripts, Shorts, ads and AI voiceovers.</p>
<div class="tool">
<textarea id="txt" rows="8" placeholder="Paste your script here..."></textarea>
<div class="row2"><label>Word count<input type="number" id="wc" min="0" value="150"></label>
<label>Speaking pace<select id="wpm"><option value="130">Slow / explainer (130 wpm)</option><option value="150" selected>Average (150 wpm)</option><option value="170">Fast / energetic (170 wpm)</option><option value="custom">Custom…</option></select></label></div>
<label id="cwrap" hidden>Custom words per minute<input type="number" id="cw" value="160"></label>
<div class="result" id="out"></div>
<h3>How many words for a target length?</h3>
<div class="row2"><label>Target length (seconds)<input type="number" id="tl" min="0" value="60"></label><div class="result" id="out2"></div></div>
</div>
<h2>Typical speaking speeds</h2>
<p>Most people speak somewhere around 130–170 words per minute when reading a script. Calm tutorials sit at the slower end; ads and short-form hooks usually run faster. The best number is <em>your own</em>: read one paragraph aloud, time it, and use the custom pace.</p>
<table><tr><th>Video length</th><th>~Words at 130 wpm</th><th>~Words at 150 wpm</th><th>~Words at 170 wpm</th></tr>
<tr><td>15 seconds</td><td>33</td><td>38</td><td>43</td></tr>
<tr><td>30 seconds</td><td>65</td><td>75</td><td>85</td></tr>
<tr><td>60 seconds</td><td>130</td><td>150</td><td>170</td></tr>
<tr><td>5 minutes</td><td>650</td><td>750</td><td>850</td></tr>
<tr><td>10 minutes</td><td>1,300</td><td>1,500</td><td>1,700</td></tr></table>
<p>Pauses, on-screen demos and B-roll add time that isn't in the word count, so leave headroom. More tips in the <a href="../../guides/voiceover-script-length-guide/">voiceover script length guide</a>.</p>
""" + related("script-duration-calculator"), """<script>
const rate=()=>wpm.value==='custom'?(+cw.value||150):+wpm.value;
function mmss(s){s=Math.round(s);return Math.floor(s/60)+' min '+String(s%60).padStart(2,'0')+' s'}
function calc(){cwrap.hidden=wpm.value!=='custom';const w=+wc.value||0,s=w/rate()*60;if(w<0||+tl.value<0||rate()<=0){out.textContent='Word count and target duration must be non-negative; pace must be positive.';out2.textContent='';return}
out.innerHTML=`<span class="big">${mmss(s)}</span> ${w.toLocaleString()} words at ${rate()} wpm`;
out2.innerHTML=`<strong>≈ ${Math.round((+tl.value||0)/60*rate()).toLocaleString()} words</strong>`}
txt.addEventListener('input',()=>{wc.value=(txt.value.match(/\\S+/g)||[]).length;calc()});
[wc,wpm,cw,tl].forEach(e=>e.addEventListener('input',calc));calc();
</script>""")

t["video-storage-calculator"] = ("""
<h1>Video Storage Calculator</h1>
<p class="lead">How much footage fits on a 256 GB card or a 2 TB drive? Enter the capacity and your recording or export bitrate.</p>
<div class="tool">
<div class="row3">
<label>Drive capacity<input type="number" id="cap" min="0" value="256"></label>
<label>Unit<select id="cu"><option value="1">GB</option><option value="1000">TB</option></select></label>
<label>Bitrate (Mbps)<input type="number" id="br" min="0" step="0.1" value="100"></label></div>
<div class="presets" id="pre"></div>
<label>Space to keep free (%)<input type="number" id="free" min="0" max="100" value="5"></label>
<div class="result" id="out"></div>
</div>
<h2>How it works</h2>
<p class="formula">Recording time (s) = usable capacity (GB) × 8000 ÷ bitrate (Mbps)</p>
<p>Drive makers count 1 GB as 1,000,000,000 bytes, and so does this calculator. Formatting and the file system use a little space, and cameras and computers slow down when a drive is almost full, so the calculator keeps a few percent free by default.</p>
<h2>Where to find your bitrate</h2>
<ul>
<li><strong>Camera recording:</strong> the bitrate is usually listed next to each recording mode in the camera menu or manual (for example "100 Mbps").</li>
<li><strong>Existing files:</strong> divide the file size by its length. A 6 GB, 8-minute clip is 6 × 8000 ÷ 480 = 100 Mbps.</li>
<li><strong>Exports:</strong> use the bitrate set in your export settings.</li>
</ul>
<p>Need the size of a single clip instead? Use the <a href="../video-file-size-calculator/">video file size calculator</a>.</p>
""" + related("video-storage-calculator"), """<script>
[25,50,100,150,200,400].forEach(b=>{const x=document.createElement('button');x.textContent=b+' Mbps';x.onclick=()=>{br.value=b;calc()};pre.appendChild(x)});
function hm(s){const h=Math.floor(s/3600),m=Math.floor(s/60)%60;return h+' h '+String(m).padStart(2,'0')+' min'}
function calc(){if(!Number.isFinite(+free.value)||+free.value<0||+free.value>100){out.textContent='Space to keep free must be between 0% and 100%.';return}const gb=(+cap.value||0)*(+cu.value)*(1-(+free.value||0)/100),b=+br.value||0;
if(!(gb>=0&&b>0)){out.textContent='Enter a capacity and bitrate.';return}
const s=gb*8000/b;out.innerHTML=`<span class="big">${hm(s)}</span> of footage at ${b} Mbps · ${(b/8*60/1000).toFixed(2)} GB per minute<br><small>Usable space ${gb.toLocaleString(undefined,{maximumFractionDigits:1})} GB</small>`}
document.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',calc));calc();
</script>""")

t["slow-motion-calculator"] = ("""
<h1>Slow Motion &amp; Frame Rate Calculator</h1>
<p class="lead">Shot at 120 fps for a 24 fps timeline? See how slow the result will be and how long the clip becomes — or work out the frame rate you need for a given slowdown.</p>
<div class="tool">
<div class="row3">
<label>Shooting frame rate (fps)<input type="number" id="sf" min="1" value="120"></label>
<label>Timeline / playback fps<input type="number" id="pf" min="1" value="24"></label>
<label>Real-time clip length (s)<input type="number" id="len" min="0" step="0.1" value="5"></label></div>
<div class="result" id="out"></div>
<h3>What frame rate do I need?</h3>
<div class="row2"><label>Desired speed (%)<input type="number" id="ds" min="1" max="100" value="25"></label><div class="result" id="out2"></div></div>
</div>
<h2>How it works</h2>
<p>When every recorded frame is played back at a lower frame rate, motion slows down by the ratio of the two:</p>
<p class="formula">Playback speed = playback fps ÷ shooting fps &nbsp;·&nbsp; New length = real length × shooting fps ÷ playback fps</p>
<h2>120 fps to 24 fps: how slow is it?</h2>
<p>120 fps footage on a 24 fps timeline plays at 24 ÷ 120 = 20% speed, so 5 seconds of action lasts 25 seconds. Going the other way, 25% speed on a 30 fps timeline needs 30 ÷ 0.25 = 120 fps.</p>
<h2>Tips</h2>
<ul>
<li>Use the full frame rate (conform or "interpret footage") rather than just slowing a clip down, so no frames are duplicated or blended.</li>
<li>Higher frame rates need faster shutter speeds and more light — a common starting point is a shutter about 1/(2 × fps).</li>
<li>If you need slower motion than your camera can shoot, frame-interpolation tools can generate in-between frames, with mixed results on fast, complex motion.</li>
</ul>
""" + related("slow-motion-calculator"), """<script>
function calc(){const s=+sf.value,p=+pf.value,l=+len.value||0;if(!(s>0&&p>0)){out.textContent='Enter both frame rates.';return}
const sp=p/s*100;out.innerHTML=sp>100?`<span class="big">${(sp/100).toFixed(2)}× speed</span> faster than real time (time-lapse effect) · new length ${(l*s/p).toFixed(2)} s`:
`<span class="big">${sp.toFixed(1)}% speed</span> ${(s/p).toFixed(2)}× slower · ${l} s of action lasts <strong>${(l*s/p).toFixed(2)} s</strong>`;
const d=+ds.value;out2.innerHTML=d>0?`Shoot at <strong>${Math.ceil(p/(d/100))} fps</strong> or higher`:''}
document.querySelectorAll('input').forEach(i=>i.addEventListener('input',calc));calc();
</script>""")

t["youtube-chapters-checker"] = ("""
<h1>YouTube Chapters Checker &amp; Formatter</h1>
<p class="lead">Paste your chapter list and this tool checks it against YouTube's chapter rules, sorts it, fixes formatting and gives you a clean list to paste into your description.</p>
<div class="tool">
<textarea id="inp" rows="9" aria-label="Chapter timestamps" placeholder="Paste timestamps, one per line">0:00 Intro
1:25 Setting up the project
4:10 Generating the first clip
9:42 Final export
</textarea>
<label>Video length (optional, mm:ss or h:mm:ss)<input id="vl" placeholder="12:30" value="12:30"></label>
<div class="result" id="checks"></div>
<textarea id="outp" rows="9" readonly></textarea>
<button id="cp" class="primary">Copy chapters</button><button id="clear">Clear chapters</button>
</div>
<h2>YouTube's chapter requirements</h2>
<ul>
<li>The first timestamp must be <strong>0:00</strong>.</li>
<li>There must be at least <strong>three</strong> timestamps, in ascending order.</li>
<li>Each chapter must be at least <strong>10 seconds</strong> long.</li>
</ul>
<p>Put each timestamp at the start of its own line in the description. Chapters can also be turned off in YouTube Studio, so check the setting if they don't appear after publishing. YouTube may also generate automatic chapters if you don't add your own.</p>
<h2>Writing good chapter titles</h2>
<ul>
<li>Describe what happens, not just a label: "Fixing blurry faces" beats "Part 3".</li>
<li>Keep titles short so they fit on the progress bar on phones.</li>
<li>Use the words people search for — chapters can appear in Google search results as "key moments".</li>
</ul>
""" + related("youtube-chapters-checker"), """<script>
function ps(t){if(!/^\\d+(?::\\d{2}){1,2}$/.test(t))return null;const p=t.split(':').map(Number);if(p.slice(1).some(x=>x>59))return null;if(p.some(isNaN)||p.length<2||p.length>3)return null;return p.reduce((a,b)=>a*60+b,0)}
function fm(s,long){const h=Math.floor(s/3600),m=Math.floor(s/60)%60,ss=String(s%60).padStart(2,'0');return long?h+':'+String(m).padStart(2,'0')+':'+ss:m+':'+ss}
function go(){const warnings=[],rows=[];for(const line of inp.value.split('\\n')){const m=line.trim().match(/^\\(?((?:\\d{1,2}:)?\\d{1,2}:\\d{2})\\)?\\s*[-–—:|]?\\s*(.*)$/);if(m){const s=ps(m[1]);if(s!==null){rows.push([s,m[2].trim()||'Untitled']);if(!m[2].trim())warnings.push('Missing chapter title at '+m[1]+' (shown as Untitled).')}else warnings.push('Invalid timestamp '+m[1]+': minutes and seconds must be 00–59.')}}
rows.sort((a,b)=>a[0]-b[0]);const len=vl.value.trim()?ps(vl.value.trim()):null;const long=rows.some(r=>r[0]>=3600)||(len&&len>=3600);
const issues=[...warnings],ok=[];if(vl.value.trim()&&len===null)issues.push('Invalid video length. Use mm:ss or h:mm:ss with minutes and seconds 00–59.');
if(!rows.length){checks.textContent='Paste your timestamps above, one per line (e.g. 0:00 Intro).';outp.value='';return}
rows[0][0]===0?ok.push('Starts at 0:00'):issues.push('First chapter must start at 0:00 (yours starts at '+fm(rows[0][0])+')');
rows.length>=3?ok.push(rows.length+' chapters (minimum 3)'):issues.push('Only '+rows.length+' chapter(s) — YouTube needs at least 3');
rows.forEach((r,i)=>{const end=i<rows.length-1?rows[i+1][0]:len;if(end!=null&&end-r[0]<10)issues.push(`"${r[1]}" is ${end-r[0]} s long — chapters must be at least 10 s`)});
if(len!=null&&rows[rows.length-1][0]>=len)issues.push('A chapter starts after the end of the video');
checks.innerHTML=(issues.length?'<strong>Fix these:</strong><br>'+issues.map(x=>'✗ '+x.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]))).join('<br>'):'<strong>Looks good — ready to paste.</strong>')+'<br>'+ok.map(x=>'✓ '+x).join('<br>');
outp.value=rows.map(r=>fm(r[0],long)+' '+r[1]).join('\\n')}
[inp,vl].forEach(e=>e.addEventListener('input',go));cp.onclick=()=>navigator.clipboard.writeText(outp.value);
document.getElementById('clear').onclick=()=>{inp.value='';go();inp.focus()};
go();
</script>""")

t["subtitle-reading-speed-checker"] = (f"""
<h1>Subtitle Reading Speed Checker</h1>
<p class="lead">Paste an SRT or VTT file to find cues that flash by too fast to read or have lines that are too long — common problems with auto-generated captions.</p>
<div class="tool">
{subtitle_input(SRT_SAMPLE + FAST_CUE)}
<div class="row2"><label>Max characters per second<input type="number" id="cps" min="5" value="17"></label>
<label>Max characters per line<input type="number" id="cpl" min="10" value="42"></label></div>
<div class="result" id="sum"></div>
<div id="list"></div>
<button id="clear">Clear</button>
</div>
<h2>What the numbers mean</h2>
<ul>
<li><strong>Characters per second (CPS)</strong> is the text length divided by how long the cue stays on screen. Higher numbers are harder to read. Many professional subtitle style guides set limits somewhere around 15–20 CPS, lower for children's content.</li>
<li><strong>Characters per line</strong> keeps text readable on phones. A limit of around 42 characters per line is a widely used guideline, with no more than two lines per cue.</li>
</ul>
<p>Set the limits to match the style guide you're working to. Everything is checked in your browser.</p>
<h2>How to fix flagged cues</h2>
<ul>
<li>Extend the cue's end time into any gap before the next cue.</li>
<li>Cut filler words — subtitles don't need every "um" and "you know".</li>
<li>Split one long cue into two shorter ones at a natural pause.</li>
</ul>
<p>Need to move all captions at once? Try the <a href="../subtitle-time-shifter/">subtitle time shifter</a>.</p>
{related("subtitle-reading-speed-checker")}
""", f"""<script>{SUB_JS}
function esc(s){{return s.replace(/[&<>]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;'}}[c]))}}
function go(){{const maxc=+cps.value||17,maxl=+cpl.value||42;let n=0,bad=[];
for(const b of blocks(inp.value)){{const lines=b.split('\\n'),i=lines.findIndex(l=>l.includes('-->'));if(i<0)continue;n++;
const ts=[];TS.lastIndex=0;let q;while((q=TS.exec(lines[i]))&&ts.length<2)ts.push(toMs(q[1],q[2],q[3],q[4]));if(ts.length<2)continue;
const txt=lines.slice(i+1).map(l=>l.replace(/<[^>]+>/g,''));const chars=txt.join(' ').length,dur=(ts[1]-ts[0])/1000;
const c=dur>0?chars/dur:Infinity,long=Math.max(...txt.map(l=>l.length)),probs=[];
if(dur<=0)probs.push('Invalid timing: end must be after start');else if(c>maxc)probs.push(`${{c===Infinity?'∞':c.toFixed(1)}} CPS`);if(long>maxl)probs.push(`line of ${{long}} chars`);if(txt.length>2)probs.push(txt.length+' lines');
if(probs.length)bad.push(`<li><strong>${{fromMs(ts[0],',')}}</strong> — ${{probs.join(', ')}}<br><small>${{esc(txt.join(' / '))}}</small></li>`)}}
sum.innerHTML=n?`<span class="big">${{bad.length}} of ${{n}} cues flagged</span>`:'Paste SRT or VTT subtitles above to check reading speed.';
list.innerHTML=bad.length?'<ul>'+bad.join('')+'</ul>':''}}
[inp,cps,cpl].forEach(e=>e.addEventListener('input',go));
document.getElementById('clear').onclick=()=>{{inp.value='';file.value='';window.fname='';go();inp.focus()}};
go();
</script>""")

t["audio-file-size-calculator"] = (f"""
<h1>Audio File Size Calculator</h1>
<p class="lead">Estimate the size of a podcast, voiceover or music file — compressed (MP3, AAC) or uncompressed (WAV).</p>
<div class="tool">
<label>Format<select id="fmt"><option value="c">Compressed (MP3 / AAC / Opus) — by bitrate</option><option value="u">Uncompressed (WAV / AIFF) — by sample rate</option></select></label>
<div id="cbox"><label>Bitrate (kbps)<select id="kb"><option>64</option><option>96</option><option selected>128</option><option>192</option><option>256</option><option>320</option></select></label></div>
<div id="ubox" hidden class="row3">
<label>Sample rate (Hz)<select id="sr"><option>44100</option><option selected>48000</option><option>96000</option></select></label>
<label>Bit depth<select id="bd"><option>16</option><option selected>24</option><option>32</option></select></label>
<label>Channels<select id="ch"><option value="1">Mono</option><option value="2" selected>Stereo</option></select></label></div>
{DUR}
<div class="result" id="out"></div>
</div>
<h2>Formulas</h2>
<p class="formula">Compressed: size (MB) = kbps × seconds ÷ 8 ÷ 1000</p>
<p class="formula">Uncompressed: size (bytes) = sample rate × (bit depth ÷ 8) × channels × seconds</p>
<p>A 10-minute stereo WAV at 48 kHz / 24-bit is 48,000 × 3 × 2 × 600 ≈ 173 MB. The same 10 minutes as a 128 kbps MP3 is about 9.6 MB — roughly 18 times smaller.</p>
<h2>Which settings to use</h2>
<ul>
<li><strong>Recording and editing:</strong> uncompressed WAV, usually 48 kHz for video work, so quality isn't lost with each edit.</li>
<li><strong>Spoken-word delivery (podcasts, voiceovers):</strong> compressed files around 96–128 kbps are common for speech.</li>
<li><strong>Music:</strong> higher bitrates such as 256–320 kbps.</li>
</ul>
<p>Combining with video? Add the audio bitrate in the <a href="../video-file-size-calculator/">video file size calculator</a>.</p>
{related("audio-file-size-calculator")}
""", f"""<script>
{DUR_JS}
function calc(){{const u=fmt.value==='u';ubox.hidden=!u;cbox.hidden=u;const t=secs();
const bytes=u?(+sr.value)*(+bd.value/8)*(+ch.value)*t:(+kb.value)*1000*t/8;
out.innerHTML=t>0?`<span class="big">${{(bytes/1e6).toLocaleString(undefined,{{maximumFractionDigits:1}})}} MB</span> ${{(bytes/1048576).toFixed(1)}} MiB · ${{(bytes*8/t/1000).toLocaleString(undefined,{{maximumFractionDigits:0}})}} kbps`:'Enter a duration.'}}
document.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',calc));calc();
</script>""")

t["time-lapse-calculator"] = (f"""
<h1>Time-lapse Calculator</h1>
<p class="lead">Find how long your time-lapse will play, or how long you need to shoot for a target video length.</p>
<div class="tool" id="timelapse">
<label>Calculate<select id="mode"><option value="shoot">video length from shooting time</option><option value="target">Shooting time from video length</option></select></label>
<div class="row2">
<label>Capture interval (seconds)<input id="interval" type="number" min="0.001" step="any" value="5" aria-describedby="interval-error"><small id="interval-error"></small></label>
<label>Playback frame rate (fps)<input id="fps" type="number" min="0.001" step="any" value="30" aria-describedby="fps-error"><small id="fps-error"></small></label>
</div>
<label id="duration-label"><span id="duration-name">Shooting time (minutes)</span><input id="duration" type="number" min="0.001" step="any" value="60" aria-describedby="duration-error"><small id="duration-error"></small></label>
<div class="result" id="out" role="status" aria-live="polite" aria-atomic="true"></div>
</div>
<h2>How to calculate a time-lapse</h2>
<p class="formula">Frames = shooting seconds ÷ capture interval<br>Video seconds = frames ÷ playback fps</p>
<p>A one-hour shoot at a five-second interval produces 720 frames. At 30 fps, those frames become a <strong>24-second video</strong>. To make 30 seconds at the same settings, capture 900 frames over 75 minutes.</p>
<p>We round frame counts down for a fixed shoot and up for a target length. The estimate budgets one full interval per frame; a camera that takes its first photo immediately may capture one extra frame. Target mode rounds up so your clip meets or exceeds the requested length.</p>
<h2>Planning your capture</h2>
<ul><li>The interval is the time between the start of consecutive exposures, including the exposure itself. Keep shutter time shorter than the interval.</li>
<li>A longer interval creates a faster-looking result. A shorter interval captures more frames and needs more storage.</li>
<li>Allow extra battery life and shooting time for setup, missed frames and weather. This calculation assumes every scheduled frame is captured.</li></ul>
<p>For a finished video's storage estimate, use the <a href="../video-file-size-calculator/">video file size calculator</a> and read the <a href="../../guides/how-to-calculate-video-file-size/">file size formula guide</a>. Photo-sequence storage depends on the average size of each image, rather than the final export bitrate.</p>
{related("time-lapse-calculator")}
""", """<script src="../../timelapse.js" defer></script>""")

# Contextual links complement the complete tool directory below each page.
TOOL_GUIDE_CONTEXT = {
    "video-bitrate-calculator": 'For the bit budget formula and common unit mistakes, read <a href="../../guides/how-to-calculate-video-file-size/">how to calculate video file size</a>.',
    "video-storage-calculator": 'For the difference between decimal and binary storage units, read the <a href="../../guides/how-to-calculate-video-file-size/">video file size guide</a>.',
    "audio-file-size-calculator": 'For bits, bytes and duration units, read the <a href="../../guides/how-to-calculate-video-file-size/">file size formula guide</a>.',
    "subtitle-time-shifter": 'Before choosing your download format, compare <a href="../../guides/srt-vs-vtt/">SRT and VTT subtitle files</a>.',
    "subtitle-reading-speed-checker": 'For caption timestamp syntax and format differences, read <a href="../../guides/srt-vs-vtt/">SRT vs VTT</a>.',
    "slow-motion-calculator": 'Slower playback makes clips longer. Use the <a href="../../guides/how-to-calculate-video-file-size/">video file size formula</a> to budget the final export.',
    "timecode-frames-calculator": 'Once you know your clip duration, the <a href="../../guides/how-to-calculate-video-file-size/">file size guide</a> explains how that duration affects export size.',
    "aspect-ratio-calculator": 'Changing dimensions alone does not set export size. The <a href="../../guides/how-to-calculate-video-file-size/">video file size guide</a> explains the role of bitrate.',
    "youtube-chapters-checker": 'Planning the sections before recording? The <a href="../../guides/voiceover-script-length-guide/">voiceover script length guide</a> helps estimate narration time; use actual playback timestamps for the final chapters.',
}
for slug, context in TOOL_GUIDE_CONTEXT.items():
    body, script = t[slug]
    t[slug] = (body.replace('<aside class="related">', '<p>' + context + '</p><aside class="related">', 1), script)

for slug, name, desc in TOOLS:
    body, script = t[slug]
    page(f"tools/{slug}/index.html", {"slow-motion-calculator": "Slow Motion Calculator: 120fps to 24fps"}.get(slug, name), desc + " Free, no sign-up, runs in your browser.", body,
         kind="tool", schema=tool_schema(slug, name, desc), script=script)

# ======================================================== GUIDES
def byline():
    return f'<p class="byline">By <a href="../../about/">{OWNER_NAME}</a> · Updated {datetime.date.today().strftime("%B %Y")}</p>'

g = {}
g["how-to-calculate-video-file-size"] = f"""
<article class="guide">
<h1>How to Calculate Video File Size (Formula + Examples)</h1>
{byline()}
<p class="lead">Every video file size comes from one simple relationship: <strong>bitrate × time</strong>. Once you understand it, you can predict exports, plan storage and hit upload limits without trial and error.</p>
<h2>The formula</h2>
<p class="formula">Size in megabytes = total bitrate (kbps) × duration (seconds) ÷ 8 ÷ 1000</p>
<p>Total bitrate is the video bitrate plus the audio bitrate. You divide by 8 because bitrates are measured in <em>bits</em> but file sizes in <em>bytes</em>, and by 1000 to go from kilobytes to megabytes.</p>
<h2>Worked examples</h2>
<table><tr><th>Video</th><th>Bitrate (video + audio)</th><th>Length</th><th>Approx. size</th></tr>
<tr><td>1080p tutorial</td><td>8 Mbps + 192 kbps</td><td>10 min</td><td>614 MB</td></tr>
<tr><td>Vertical Short</td><td>10 Mbps + 192 kbps</td><td>45 s</td><td>57 MB</td></tr>
<tr><td>720p screen recording</td><td>2.5 Mbps + 128 kbps</td><td>30 min</td><td>591 MB</td></tr>
<tr><td>4K B-roll clip</td><td>45 Mbps + 0 (no audio)</td><td>20 s</td><td>113 MB</td></tr></table>
<p>Take the first row: 8,000 + 192 = 8,192 kbps. Multiply by 600 seconds = 4,915,200 kilobits. Divide by 8 = 614,400 kilobytes, or about 614 MB. You can check any of these with the <a href="../../tools/video-file-size-calculator/">video file size calculator</a>.</p>
<h2>Working backwards from a size limit</h2>
<p>Flip the formula to find the bitrate you can afford:</p>
<p class="formula">Video kbps = target MB × 8000 ÷ seconds − audio kbps</p>
<p>A 3-minute (180 s) clip that must fit in 50 MB with 128 kbps audio: 50 × 8000 ÷ 180 = 2,222 kbps total, minus 128 = about <strong>2,094 kbps</strong> of video. Leave a few percent of headroom for container overhead — the <a href="../../tools/video-bitrate-calculator/">bitrate calculator</a> does this automatically.</p>
<p>For recording capacity, use the <a href="../../tools/video-storage-calculator/">video storage calculator</a>. For an audio-only delivery, use the <a href="../../tools/audio-file-size-calculator/">audio file size calculator</a>.</p>
<h2>Four reasons estimates come out wrong</h2>
<ol>
<li><strong>Mixing up Mb and MB.</strong> Bitrates use lowercase "b" (bits); file sizes use uppercase "B" (bytes). 8 Mbps is 1 MB per second, not 8.</li>
<li><strong>Variable bitrate.</strong> With VBR, the number you set is a target average. Static shots use less, action uses more, so the final size can land either side of the estimate.</li>
<li><strong>Binary vs decimal units.</strong> Windows reports sizes in binary units (1 MB shown = 1,048,576 bytes), so a 614 MB file appears as about 586 MB in File Explorer.</li>
<li><strong>Forgetting audio.</strong> Audio is small next to video, but on long, low-bitrate exports 192 kbps can still make up a noticeable share of the file.</li>
</ol>
<h2>What resolution has to do with it</h2>
<p>Resolution doesn't appear in the formula — only bitrate does. A 4K and a 720p export at the same bitrate produce the same file size; the 4K one just spreads those bits over more pixels and may look worse. That's why choosing the bitrate, not the resolution, is how you control size.</p>
</article>
"""
g["voiceover-script-length-guide"] = f"""
<article class="guide">
<h1>How Long Is My Script? Words-per-Minute Guide for Voiceovers</h1>
{byline()}
<p class="lead">Writing to a fixed length — a 30-second ad, a 60-second Short, a 10-minute tutorial — is much easier when you know roughly how many words fit. Here's how to estimate it and how to tighten it once you record.</p>
<h2>The quick answer</h2>
<p>At an average reading pace of about <strong>150 words per minute</strong>:</p>
<ul>
<li>15-second hook or ad: about 35–40 words</li>
<li>30-second video: about 75 words</li>
<li>60-second Short or Reel: about 150 words</li>
<li>5-minute video: about 750 words</li>
<li>10-minute video: about 1,500 words</li>
</ul>
<p>Paste your own script into the <a href="../../tools/script-duration-calculator/">script duration calculator</a> to get a time for your exact word count and pace.</p>
<h2>Why pace varies so much</h2>
<p>A calm explainer read slowly can sit near 130 wpm; an energetic ad can push 170 or more. Technical words, numbers and names slow you down. Short, punchy sentences speed you up. That's a spread of over 25% — enough to turn a planned 60-second video into 75 seconds.</p>
<h2>Find your real pace in two minutes</h2>
<ol>
<li>Pick a paragraph of your script of around 100 words.</li>
<li>Read it out loud at the energy you'll use on camera and time it.</li>
<li>Words ÷ seconds × 60 = your words per minute. Use that number as the custom pace in the calculator.</li>
</ol>
<h2>Timing AI voiceovers</h2>
<p>AI voices tend to be steadier than humans, which makes estimating easier, but each voice has its own natural speed and most text-to-speech tools let you adjust it. Generate one test paragraph, measure the result the same way as above, and you'll have an accurate pace for that voice. Also remember:</p>
<ul>
<li>Punctuation controls pauses. Commas, full stops and line breaks add small gaps that add up across a long script.</li>
<li>Numbers, symbols and abbreviations may be read out longer than you expect ("$1.5M" becomes several words).</li>
<li>Leave room for visuals. Demos, B-roll and on-screen text often need a beat of silence.</li>
</ul>
<p>After recording, check caption pacing with the <a href="../../tools/subtitle-reading-speed-checker/">subtitle reading speed checker</a> and organise longer videos with the <a href="../../tools/youtube-chapters-checker/">YouTube chapters checker</a>.</p>
<h2>Cutting a script that runs long</h2>
<ul>
<li>Delete the throat-clearing intro — start with the most interesting line.</li>
<li>Replace phrases with words: "in order to" → "to", "at this point in time" → "now".</li>
<li>Show, don't say. If the screen shows the button, you don't need to describe it.</li>
<li>Cut one idea rather than rushing all of them. Fast delivery reads as nervous.</li>
</ul>
</article>
"""
g["srt-vs-vtt"] = f"""
<article class="guide">
<h1>SRT vs VTT: What's the Difference and Which Should You Use?</h1>
{byline()}
<p class="lead">SRT and VTT are the two subtitle formats you'll meet most often. They look almost identical, but a few small differences decide where each one works.</p>
<h2>Side by side</h2>
<div class="row2">
<pre>1
00:00:01,000 --> 00:00:03,500
Hello and welcome!

2
00:00:04,000 --> 00:00:06,000
Let's get started.</pre>
<pre>WEBVTT

00:00:01.000 --> 00:00:03.500
Hello and welcome!

00:00:04.000 --> 00:00:06.000 align:start
Let's get started.</pre></div>
<p>Left is SRT (SubRip), right is VTT (WebVTT).</p>
<h2>The differences that matter</h2>
<table><tr><th></th><th>SRT</th><th>VTT</th></tr>
<tr><td>Header</td><td>None</td><td>Must start with <code>WEBVTT</code></td></tr>
<tr><td>Millisecond separator</td><td>Comma (<code>00:00:01,000</code>)</td><td>Period (<code>00:00:01.000</code>)</td></tr>
<tr><td>Cue numbers</td><td>Expected, counting from 1</td><td>Optional identifiers</td></tr>
<tr><td>Hours in timestamp</td><td>Always included</td><td>Optional (<code>01:00.000</code> is valid)</td></tr>
<tr><td>Positioning and styling</td><td>Not standard (some players read basic tags)</td><td>Built in: cue settings, CSS styling, comments</td></tr>
<tr><td>HTML5 video <code>&lt;track&gt;</code></td><td>Not supported by browsers</td><td>The format browsers use</td></tr></table>
<h2>Which should you use?</h2>
<ul>
<li><strong>Uploading to a video platform or social network:</strong> SRT is the most widely accepted option. Many platforms take both — check the upload form.</li>
<li><strong>Embedding video on your own website</strong> with the HTML <code>&lt;video&gt;</code> tag: you need VTT.</li>
<li><strong>Editing software:</strong> most editors import SRT; support for VTT varies.</li>
<li><strong>Need captions positioned or styled</strong> (for example, moved to the top so they don't cover on-screen text): VTT.</li>
</ul>
<p>If you only keep one master file, SRT is the safer choice — it converts to VTT cleanly, while VTT's extra styling is lost going the other way.</p>
<p>Whichever format you choose, use the <a href="../../tools/subtitle-reading-speed-checker/">subtitle reading speed checker</a> to find captions that disappear too quickly.</p>
<h2>Converting between them</h2>
<p>Because the formats are so close, conversion is mostly mechanical: add or remove the header, swap commas and periods, and renumber cues. The free <a href="../../tools/srt-to-vtt-converter/">SRT ⇄ VTT converter</a> does it in your browser. If the converted captions are out of sync, use the <a href="../../tools/subtitle-time-shifter/">subtitle time shifter</a>.</p>
</article>
"""
GUIDE_SEARCH_TITLES = {
    "how-to-calculate-video-file-size": "How to Calculate Video File Size",
    "voiceover-script-length-guide": "Voiceover Script Length: Words to Minutes",
    "srt-vs-vtt": "SRT vs VTT: Subtitle Formats Compared",
}
for slug, title, desc in GUIDES:
    page(f"guides/{slug}/index.html", GUIDE_SEARCH_TITLES[slug], desc, g[slug] + related("", "../../"), kind="guide", schema=guide_schema(slug, title, desc))

# ======================================================== INDEX PAGES
def cards(items, base):
    return '<div class="cards">' + "".join(f'<a class="card" href="{base}{s}/"><h3>{n}</h3><p>{d}</p></a>' for s, n, d in items) + "</div>"

page("index.html", f"{SITE_NAME} — {TAGLINE}", "Free browser tools for video creators: file size and bitrate calculators, aspect ratio, subtitle converters, timecode and script timing. No sign-up, no uploads.", f"""
<section class="hero"><h1>Quick maths for video creators</h1>
<p class="lead">Free calculators and subtitle tools for editors, YouTubers and anyone making video with AI. No sign-up, no watermarks, and your files never leave your browser.</p></section>
<h2>Tools</h2>{cards(TOOLS, "tools/")}
<h2>Guides</h2>{cards(GUIDES, "guides/")}
""", schema={"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/"})
page("tools/index.html", "Free Video Tools", "All ClipCalc tools for video creators: calculators, subtitle converters and timing tools.", f"<h1>Free video tools</h1><p class='lead'>Every tool runs entirely in your browser.</p>{cards(TOOLS, './')}")
page("guides/index.html", "Video Creator Guides", "Practical guides on file sizes, bitrates, subtitles and script timing for video creators.", f"<h1>Guides</h1><p class='lead'>Plain-English explanations behind the tools.</p>{cards(GUIDES, './')}")

# ======================================================== TRUST / LEGAL PAGES
page("about/index.html", "About", f"Who runs {SITE_NAME} and why.", f"""
<h1>About {SITE_NAME}</h1>
<p>{SITE_NAME} is run by {OWNER_NAME}, a video editor and frontend developer who makes tutorial and review videos for AI video and audio tools, and runs the editing studio <a href="https://vidzcutproductions.com" rel="noopener">VidzCut Productions</a>.</p>
<p>Making those videos means doing the same small calculations over and over: will this export fit the upload limit, what bitrate do I need, how long will this voiceover run, why are these captions two seconds late. {SITE_NAME} collects the tools I built for myself, cleaned up so anyone can use them.</p>
<h2>How the tools work</h2>
<p>Every tool runs in your browser with JavaScript. Subtitle files you open are read locally and never uploaded to a server.</p>
<h2>Accuracy</h2>
<p>The formulas behind each tool are explained on its page. If you find a mistake or want a tool added, please <a href="../contact/">get in touch</a>.</p>
""")
page("contact/index.html", "Contact", f"Contact {SITE_NAME}.", f"""
<h1>Contact</h1>
<p>Contact details are temporarily unavailable. Please check back later.</p>
""")
page("privacy-policy/index.html", "Privacy Policy", f"How {SITE_NAME} handles data, cookies and advertising.", f"""
<h1>Privacy Policy</h1>
<p class="muted">Last updated: {datetime.date.today().strftime("%B %d, %Y")}</p>
<p>This policy explains what information is collected when you use {SITE_URL.replace('https://','')} ("{SITE_NAME}", "we").</p>
<h2>Files and text you enter in the tools</h2>
<p>All tools run in your browser. Subtitle files, scripts and numbers you enter are processed on your device and are not sent to or stored on our servers.</p>
<h2>Server logs</h2>
<p>Our hosting provider may automatically record standard technical information such as IP address, browser type and pages requested, for security and performance purposes.</p>
<h2>Advertising and cookies</h2>
<p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites.</p>
<p>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet.</p>
<p>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="noopener">Google Ads Settings</a>. You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="noopener">www.aboutads.info</a>. To learn more, see <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses information from sites that use its services</a>.</p>
<p>Visitors in the European Economic Area, the UK and Switzerland are shown a consent message before personalised ads or cookies are used, and can change their choice at any time.</p>
<h2>Analytics</h2>
<p>We may use privacy-respecting analytics or Google Search Console data to understand which pages are useful. This data is aggregated and not used to identify you.</p>
<h2>Children</h2>
<p>This site is not directed at children under 13, and we do not knowingly collect their personal information.</p>
<h2>Contact</h2>
<p>For contact availability, see the <a href="../contact/">Contact page</a>.</p>
""")
page("terms/index.html", "Terms of Use", f"Terms for using {SITE_NAME}.", f"""
<h1>Terms of Use</h1>
<p>By using {SITE_NAME} you agree to these terms.</p>
<h2>Use of the tools</h2>
<p>The tools are provided free of charge for personal and commercial use. Results are estimates based on the formulas described on each page; always check important outputs (such as files you deliver to clients) before relying on them.</p>
<h2>No warranty</h2>
<p>The site is provided "as is" without warranties of any kind. We are not liable for any loss arising from the use of the site or its results.</p>
<h2>Content</h2>
<p>Text and code on this site belong to {SITE_NAME} unless stated otherwise. You may link to any page freely.</p>
<h2>Changes</h2>
<p>We may update these terms; the current version is always on this page. For contact availability, see the <a href="../contact/">Contact page</a>.</p>
""")
page("404.html", "Page not found", "Page not found.", '<h1>Page not found</h1><p>That page doesn\'t exist. Try the <a href="/tools/">tools</a> or <a href="/">home page</a>.</p>')

# ======================================================== WRITE
if os.path.isdir(OUT):
    shutil.rmtree(OUT)
for p in pages:
    fp = os.path.join(OUT, p["path"])
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(layout(p))

for asset in ("style.css", "timelapse.js"):
    shutil.copy(os.path.join(os.path.dirname(OUT), asset), os.path.join(OUT, asset))
# Keep verification files and other public assets across clean builds.
public_dir = os.path.join(os.path.dirname(OUT), "public")
if os.path.isdir(public_dir):
    shutil.copytree(public_dir, OUT, dirs_exist_ok=True)
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
urls = [p["path"].replace("index.html", "") for p in pages if p["path"] != "404.html"]
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{SITE_URL}/{u}</loc><lastmod>{TODAY}</lastmod></url>\n")
    f.write("</urlset>\n")
if ADSENSE_CLIENT:
    with open(os.path.join(OUT, "ads.txt"), "w") as f:
        f.write(f"google.com, {ADSENSE_CLIENT.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
print(f"Built {len(pages)} pages into {OUT}")
