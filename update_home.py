# Put beside index.html, then run: python update_home.py
import re, shutil
s = open('index.html', encoding='utf-8').read()
if 'BN 10083335' in s: raise SystemExit('Already updated.')
shutil.copy('index.html', 'index.backup.html')
missed = []
def sub(pattern, new, count=1):
    global s
    s, n = re.subn(pattern, lambda m: new, s, count=count, flags=re.S)
    if not n: missed.append(pattern)

SITE = 'https://www.megagrace.site/'
TITLE = 'Mega Grace Computer Intel | Website, App & Software Developer in Nigeria'
DESC = 'CAC-registered tech company (BN 10083335) building websites, apps, online stores and business systems in Nigeria. Get found, get trusted, grow.'

# Search and social sharing
sub(r'<title>.*?</title>', f'<title>{TITLE}</title>')
sub(r'<meta name="description"[^>]*>', f'<meta name="description" content="{DESC}"/>')
sub(r'<meta name="keywords"[^>]*>', '<meta name="keywords" content="website developer Nigeria, web design Lagos, app developer Nigeria, business management software Nigeria, ecommerce website Nigeria, church website design, SEO Nigeria, software company Ogun State, Mega Grace Computer Intel"/>')
for key in ('og:title', 'twitter:title'):
    sub(rf'<meta (property|name)="{key}"[^>]*>', f'<meta {"property" if key[0]=="o" else "name"}="{key}" content="{TITLE}"/>')
sub(r'<meta property="og:description"[^>]*>', f'<meta property="og:description" content="{DESC}"/>')
sub(r'<meta name="twitter:description"[^>]*>', f'<meta name="twitter:description" content="{DESC}"/>')
sub(r'<meta property="og:image" [^>]*>', f'<meta property="og:image" content="{SITE}og-image.jpg"/>')
sub(r'<meta name="twitter:image" [^>]*>', f'<meta name="twitter:image" content="{SITE}og-image.jpg"/>')
sub(r'og:image:width" content="512"', 'og:image:width" content="1200"')
sub(r'og:image:height" content="512"', 'og:image:height" content="630"')
sub(r'twitter:card" content="summary"', 'twitter:card" content="summary_large_image"')
sub(r'"telephone": "\+2349032473005",', '"telephone": "+2349032473005",\n  "email": "megagracedev@gmail.com",\n  "identifier": "BN 10083335",')

# Brand colours from the logo
sub(r':root\{.*?\}', ':root{\n    --bg:#ffffff; --bg-alt:#f6f5fd; --ink:#070a36; --muted:#5f627c; --line:#e9e7f6;\n    --pink:#8b3fd1; --pink-deep:#4f5bd0; --gold:#6db8f5; --green:#2fa563;\n  }')
s = s.replace('rgba(229,51,95', 'rgba(139,63,209').replace('#e8b94d', '#6db8f5').replace('#0d0d12', '#070a36')
s = s.replace("startsWith('$') ? '#e5335f'", "startsWith('$') ? '#d872e8'").replace('#e5335f', '#8b3fd1')
s = s.replace('name="theme-color" content="#ffffff"', 'name="theme-color" content="#070a36"')

# Logo icon
s = s.replace('href="Logo.png"', 'href="logo-mark.png"').replace('<img src="Logo.png"', '<img src="logo-mark.png"')

# CAC registration and email
sub(r'(?<=Graphics</p>)', '\n      <p class="who-tagline"><strong>✔ CAC Registered · BN 10083335</strong></p>')
sub(r'Lagos, Nigeria</div>\s*</div>\s*</footer>', 'Lagos, Nigeria<br>CAC Registered · BN 10083335</div>\n  </div>\n</footer>')
sub(r'(?=<div class="line"><svg[^\n]*Lagos, Nigeria</div>)', '<div class="line">✉ <a href="mailto:megagracedev@gmail.com">megagracedev@gmail.com</a></div>\n        ')

# Mission and vision
sub(r'(?=<section id="services">)', '''<section id="mission">
  <div class="wrap">
    <div class="section-head"><h2>Helping you become visible</h2></div>
    <div class="grid-3" style="grid-template-columns:repeat(auto-fit,minmax(260px,1fr))">
      <div class="card"><h3>Our mission</h3><p>To make businesses, ministries and individuals visible and competitive online through well-built websites, clear branding and smart technology that is affordable and dependable.</p></div>
      <div class="card"><h3>Our vision</h3><p>To be one of Africa's most trusted technology partners, where any idea, however small, can be found, trusted and grown.</p></div>
    </div>
  </div>
</section>

''')

# Remove the sample reviews (section and script together)
sub(r'<section id="reviews">.*?</section>\s*', '')
sub(r'// ---- Reviews marquee ----.*?(?=// ---- Scroll reveal)', '')

# Share buttons
u = 'https%3A%2F%2Fwww.megagrace.site%2F'
links = [('WhatsApp', f'https://wa.me/?text={u}'), ('Facebook', f'https://www.facebook.com/sharer/sharer.php?u={u}'),
         ('X', f'https://twitter.com/intent/tweet?url={u}'), ('LinkedIn', f'https://www.linkedin.com/sharing/share-offsite/?url={u}'),
         ('Telegram', f'https://t.me/share/url?url={u}')]
btns = ''.join(f'<a class="btn-outline" target="_blank" rel="noopener" href="{h}">{n}</a>' for n, h in links)
sub(r'(?=<footer>)', f'<div class="wrap" style="text-align:center;padding-bottom:56px"><h3 style="margin-bottom:16px">Share Mega Grace</h3><div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap">{btns}</div></div>\n\n')

open('index.html', 'w', encoding='utf-8').write(s)
print('Done.' if not missed else 'Done, but not found: ' + str(missed))
