# ClipCalc launch plan: traffic and AdSense

**What this is:** a site of free browser tools for video creators, with guides alongside. Tool sites are a good fit for AdSense because people find them through search, come back to them, and stay on the page while they use them. The topic also matches your own work (editing, AI video tools, voiceovers), and that first-hand experience is what Google's quality systems look for.

**Expect this timeline:** a new domain usually needs **3–9 months** before Google search sends steady traffic. Money comes from the number of pages that rank, so the plan below is about adding useful pages every week, not about tricks.

---

## Never do these (they get AdSense accounts banned or sites de-ranked)
- **Buying traffic, using traffic bots or "traffic exchange" sites, or asking anyone to click your ads.** AdSense counts this as invalid traffic, and accounts get closed for it permanently.
- **Clicking your own ads.** Use the AdSense preview tool or an ad blocker when you check your own site.
- **Mass-publishing AI articles.** Google's spam updates in 2026 went after scaled AI content, and many sites lost most of their traffic. AI can help you draft, but every page has to carry your own testing, screenshots and opinions.
- **Buying backlinks or PBN links.**

---

## Week 1: launch (your part needs your accounts, about 2 hours)
1. **Buy clipcalc.com** (~$10/yr from Cloudflare Registrar, Namecheap or Porkbun). The site is already built for this domain.
2. **Set up an inbox for the contact address** (Cloudflare Email Routing is free and forwards to your Gmail).
3. **Edit the CONFIG block in `build.py`** (SITE_URL and CONTACT_EMAIL), then run `python3 build.py`.
4. **Deploy for free on Cloudflare Pages:** dash.cloudflare.com → Workers & Pages → Create → Pages → *Upload assets* → drag in the `dist` folder → connect your custom domain. Netlify Drop works the same way.
5. **Google Search Console:** add the domain property, verify it with the DNS record, and submit `https://www.clipcalc.com/sitemap.xml`. Use *URL Inspection → Request indexing* on the home page and all 7 tool pages.
6. **Bing Webmaster Tools:** import the site from Search Console in one click. Bing also feeds DuckDuckGo and ChatGPT search.

## Weeks 1–8: build up content (this is what brings traffic)
Aim for **2 new pages a week**. Alternate between a new tool and a guide built on your own experience. Tell me which item is next and I'll build it into the generator.

**Already built (12 tools):** file size, bitrate, aspect ratio, SRT⇄VTT, subtitle shifter, timecode⇄frames, script duration, video storage, slow motion/frame rate, YouTube chapters, subtitle reading speed, audio file size.

**Next tools to add** (each one targets a search people actually make):
- Video upload size limit checker: pick a platform and duration, get the bitrate needed (check each platform's current limits first)
- Words-to-speech cost estimator for AI voice tools
- Image/thumbnail resizer to exact pixel sizes (canvas, runs in the browser)
- Video compression ratio / bits-per-pixel calculator
- Time-lapse calculator (interval, frames, final length)
- Render time estimator

**Guides only you can write well** (these are your E-E-A-T advantage, so add your own screenshots and real results):
- "I tested [Higgsfield / PixVerse / Dreamina] for 30 days: real results"
- "Best export settings for AI-generated video on YouTube Shorts"
- "How I time ElevenLabs voiceovers to B-roll"
- "Higgsfield vs PixVerse vs Dreamina for short-form: same prompt compared"
- "Why AI video looks blurry after upload (and the bitrate fix)", which links to your tools

Every guide should link to at least one tool, and every tool page should link to a related guide.

## Distribution (gets the first visitors while Google catches up)
- **Your own videos:** when a tutorial mentions export settings, subtitles or voiceover timing, put a ClipCalc link in the description and pinned comment. This is your biggest advantage.
- **Answer real questions:** on Reddit (r/VideoEditing, r/premiere, r/davinciresolve, r/NewTubers, r/AIVideo) and in Facebook or Discord editing groups, link a tool *only when it answers the question being asked*. No drive-by posting.
- **List the site on tool directories** for some first backlinks: AlternativeTo, Product Hunt (launch once there are about 12 tools), and "free tools for creators" roundup posts (email the authors).
- **VidzCut Productions:** add a "Free tools" link in its footer. It's a relevant link, and it helps both sites.

## AdSense: when and how
**Apply once:** the domain is live, the site has about **12–15 pages of real content** (tools plus guides), Search Console shows the pages indexed, and you're getting some organic visits. Google sets no minimum for traffic or post count, but sites that look finished and trustworthy get approved far more often. The About, Contact and Privacy pages are already built in.

1. adsense.google.com → sign up with your site URL, choosing Pakistan as the payment country.
2. Copy your publisher ID (`ca-pub-…`), paste it into `ADSENSE_CLIENT` in `build.py`, rebuild and re-upload. That adds the AdSense code to every page and creates `ads.txt` automatically.
3. In AdSense, go to **Privacy & messaging** and turn on the **European regulations (GDPR) message**. A certified consent message is required for EEA/UK visitors, and the privacy policy already describes it.
4. Request review. Approval usually takes from a few days to a few weeks. If you're rejected, the email names the reason. Fix it, add more content, and apply again.
5. After approval, turn on **Auto ads**, but keep the density moderate. Tool pages earn more when the tool itself stays easy to use, because people come back.
6. Payment: Google pays once your balance reaches the threshold (US$100). It verifies your address with a PIN sent by post, so make sure your address is correct.

## Grow the revenue
- In Search Console, check which pages get impressions but few clicks, and rewrite their titles and descriptions.
- Expand the pages that already rank: add FAQs and examples, and link to them from new pages.
- Add affiliate links where they genuinely fit (editing software, AI tools you already pay for, hosting). Affiliate income often beats AdSense on review guides.
- Look at **Ezoic** or **Mediavine Journey** once the site is getting steady traffic. They often pay more than AdSense.

## Monthly checklist
- [ ] 8+ new pages published
- [ ] Search Console: no indexing errors; act on any new queries showing up
- [ ] 2–3 genuine community answers with links
- [ ] Links to ClipCalc added to your own videos
- [ ] Older pages refreshed (dates, new examples)

## Implementation progress — December 4, 2026

- Built week 1's time-lapse calculator from the Word roadmap: shooting time to video length, target video length to shooting time, frame counts, fractional playback rates and input validation.
- Added it to tool listings, related tools and the generated sitemap. The site now has 13 tools and 3 published guides.
- Prepared the unpublished guide outline in `drafts/week-1-export-settings.md`. Original screenshots and export test results are still needed before publication.
- Rebuild locally with `python3 build.py`; deploy the resulting `dist` folder using the existing launch instructions.
- Domain purchase, inbox setup, hosting deployment and search-engine account setup remain outstanding; no account or live-site changes were made.
