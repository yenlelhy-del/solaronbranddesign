"""Apply the SolarOn Brand Guideline 2027 to every generated page (idempotent).

- New lowercase logo (SVG) in header and footer; legacy PNGs replaced in assets.
- Favicon set from the power-button icon.
- Font: Be Vietnam Pro only (guideline v1.2) – 800 headings, 700 sub-headings and buttons, 600 labels, 400 text.
- Colour rules: Tropical Green only on dark backgrounds; green text on light backgrounds uses Leaf #007543;
  primary buttons have Navy text; no gradients on hero blocks.
- Brand name written “SolarOn” in text (logo stays lowercase).
"""
from pathlib import Path
import re
import sys

MARK = 'id="brand-2027"'
LEAF, NAVY, GREEN = '#007543', '#071B49', '#00CB6E'

FONT_LINK = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
FRAUNCES = '&family=Fraunces:ital,opsz,wght,SOFT@1,9..144,500..700,100'  # chữ nghiêng cũ của Nhà xanh, không còn dùng
OLD_FONT_LINK = '<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600..800&display=swap" rel="stylesheet">'
ICONS = ('<link rel="icon" href="/assets/brand/favicon.ico" sizes="any">'
         '<link rel="icon" type="image/svg+xml" href="/assets/brand/favicon.svg">'
         '<link rel="apple-touch-icon" href="/assets/brand/apple-touch-icon.png">'
         '<meta name="theme-color" content="#071B49">')

HEAD_FONT = "'Be Vietnam Pro',Arial,sans-serif"
COMMON_CSS = f"""
:root{{--green-on-white:{LEAF};--deepgreen:{LEAF};--blue:{NAVY}}}
h1,h2,h3,.about-h1{{font-family:{HEAD_FONT};font-variation-settings:normal;letter-spacing:-0.01em!important}}
h1,h2{{font-weight:800}}
.btn.primary{{color:{NAVY}!important}}
.pill,.badge,.about-page .intro-note strong,.about-page .process-no,.about-page .about-overline,
.brand-eyebrow,.brand-capabilities span,.brand-actions a,.brand-logo-action{{color:{LEAF}!important}}
.about-page .about-hero .about-overline{{color:{GREEN}!important}}
.brand-actions a{{border-bottom-color:{LEAF}!important}}
.about-page .about-hero{{background:{NAVY}!important}}
.eyebrow,.section-tag,.hybrid-modes button,.system-motion{{color:{LEAF}!important}}
.about-page .about-hero .eyebrow,.system-explainer .section-tag,.system-explainer .eyebrow{{color:{GREEN}!important}}
.btn{{font-family:'Be Vietnam Pro',Arial,sans-serif;letter-spacing:0}}
/* không gradient trang trí: khối phẳng theo bảng màu (giữ lớp phủ ảnh để đọc chữ) */
.about-page .about-cta,.system-explainer{{background:{NAVY}!important}}
.brand-section{{background:#F7F8FA!important}}
.audience-selector{{background:#F7F8FA!important;border-color:#E2E6EE!important}}
.audience-selector:before,.about-page .hero-visual:before,.journey-card:before{{background:none!important;filter:none!important}}
.fakechart{{background:#F7F8FA!important}}.fakechart div{{background:{GREEN}!important}}
"""
# Fallback: Tropical Green text that ends up on a light background is switched to Leaf (guideline contrast rule)
LEAF_JS = """<script id="brand-2027-contrast">(function(){
function rgb(c){var m=c&&c.match(/[\\d.]+/g);if(!m||m.length<3)return null;if(m.length>3&&+m[3]===0)return null;return m.map(Number)}
function lum(m){var f=function(v){v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(m[0])+.7152*f(m[1])+.0722*f(m[2])}
function green(m){return m&&m[0]<70&&m[1]>140&&m[2]<150}
function bgL(e){while(e&&e.nodeType===1){var s=getComputedStyle(e);if(s.backgroundImage&&s.backgroundImage!=='none'){if(s.backgroundImage.indexOf('url(')>-1)return null;var c=rgb((s.backgroundImage.match(/rgba?\\([^)]*\\)/)||[])[0]);return c?lum(c):null}var b=rgb(s.backgroundColor);if(b)return lum(b);e=e.parentElement}return 1}
function run(){document.querySelectorAll('body *').forEach(function(e){var cs=getComputedStyle(e);
var ls=parseFloat(cs.letterSpacing);if(ls<0&&ls<-.0101*parseFloat(cs.fontSize))e.style.setProperty('letter-spacing','-0.01em','important');
var bg=rgb(cs.backgroundColor);if(green(bg)&&e.textContent.trim()){e.style.setProperty('background-color','#00CB6E','important');e.style.setProperty('color','#071B49','important');return}
if(green(rgb(cs.color))){var l=bgL(e);if(l!==null&&l>.5)e.style.setProperty('color','#007543','important');else if(l!==null)e.style.setProperty('color','#00CB6E','important')}})}
if(document.readyState!=='loading')run();else document.addEventListener('DOMContentLoaded',run);document.addEventListener('click',function(){setTimeout(run,50)})})();</script>"""
# “Nhà xanh” brochure: map its own palette onto the brand palette
NHA_XANH_CSS = f"""
:root{{--leaf:{LEAF};--forest:{NAVY};--forest2:#030D26;--moss:#3A4660;--bloom:#FFC447;--sun:#FFC447;--sage:#DDF7EA;--sand:#F7F1E6;--bg:#FFFFFF;--ink:{NAVY};--mute:#3A4660;--line:#E2E6EE}}
/* bỏ gradient trang trí → khối phẳng theo bảng màu */
.hx .dash{{background:{GREEN}!important}}.hx mark::before{{background:#FFC447!important}}
.hero{{background:#DDF7EA!important}}.eco,.res{{background:#DDF7EA!important}}
.stage2.f{{background:#EEF8F1!important}}.stage2.g{{background:#EEF6FA!important}}
.after,.luxe,.call{{background:{NAVY}!important}}
.tr .now{{background:{NAVY}!important}}.tr .aft{{background:{GREEN}!important}}
.line i{{background:repeating-linear-gradient(90deg,#E2E6EE 0 8px,#F7F8FA 8px 16px)!important}}.line::after{{background:{GREEN}!important}}
/* điện thoại */
@media (max-width:600px){{
 .top{{padding:10px 16px!important;gap:12px}}
 .logo img{{height:26px!important}}
 .top .btn{{min-height:44px!important;padding:0 16px!important;font-size:14px!important}}
 .hcard{{padding:24px 20px 22px!important}}
 .hx{{line-height:1.02!important;margin:4px 0 16px!important}}
 .hx .dash{{display:none!important}}
 .hx .l1{{font-size:clamp(42px,12vw,60px)!important;gap:.08em!important}}
 .hx .l2{{font-size:clamp(40px,11.4vw,58px)!important;margin-top:.04em!important}}
 .hcard>p{{font-size:17px!important;line-height:1.55!important}}
 .hcard .row{{display:grid!important;grid-template-columns:1fr;gap:10px!important}}
 .hcard .row .btn{{width:100%;min-height:52px!important;font-size:16px!important}}
 .chips{{gap:6px!important}}.chips span{{font-size:13.5px!important;padding:7px 10px 7px 24px!important}}.chips span::before{{left:8px!important}}
 .hint,.calc .hint,small,.lbl,.small{{font-size:14px!important;line-height:1.5!important}}
 li,p{{font-size:max(1em,15px)}}
 .calc .seg button{{min-height:44px!important;font-size:15px!important}}
 .band{{padding-left:16px!important;padding-right:16px!important}}
 .tel,footer a{{display:inline-flex;align-items:center;min-height:44px}}
}}
.hx .l1{{font-family:{HEAD_FONT}!important;font-style:normal!important;font-weight:800!important;font-variation-settings:normal!important;letter-spacing:-0.01em!important}}
"""

LOGO_PRIMARY = '<img class="solaron-logo" src="/assets/brand/solaron_Logo_Primary_web.svg" width="2048" height="449" alt="SolarOn" decoding="async">'
LOGO_REVERSE = '<img class="solaron-logo" src="/assets/brand/solaron_Logo_Reverse_web.svg" width="2048" height="449" alt="SolarOn" decoding="async">'


# Nhà xanh: màu chữ gõ cứng → bảng màu thương hiệu (giữ nguyên màu tranh minh hoạ)
NHA_XANH_MAP = {
    '#102033': NAVY, '#04260F': NAVY, '#164A33': NAVY, '#D9603B': NAVY, '#C0472A': NAVY,
    '#3D5A4A': '#3A4660', '#3D4D60': '#3A4660', '#506176': '#3A4660', '#5B6A7C': '#3A4660', '#B8775F': '#3A4660',
    '#1E9E5A': LEAF, '#7FE0A6': GREEN, '#CFE2D4': '#C9D2E3', '#A9C4B3': '#C9D2E3',
    '#FFC65C': '#FFC447', '#FBF7EE': '#FFFFFF', '#F5EEE1': '#F7F1E6', '#E8F3E2': '#DDF7EA', '#EAF6E4': '#DDF7EA',
    'rgba(16,32,51': 'rgba(7,27,73', 'rgba(19,64,47': 'rgba(7,27,73',
}


def remap_styles(page, mapping):
    def fix(m):
        css = m.group(0)
        for a, b in mapping.items():
            css = re.sub(re.escape(a) + (r'\b' if a.startswith('#') else ''), b, css, flags=re.I)
        return css
    return re.sub(r'<style(?![^>]*brand-2027)[^>]*>.*?</style>', fix, page, flags=re.S)


def brand_name(text):
    """SOLARON → SolarOn in text, titles and schema; keep file names (SOLARON_…) and lowercase domains."""
    return re.sub(r'(?<![\w/.-])SOLARON(?![\w])', 'SolarOn', text)


def refresh(page, nha_xanh=False):
    """Page already branded: swap in the current CSS, font link and contrast script (keeps it idempotent)."""
    css = COMMON_CSS + (NHA_XANH_CSS if nha_xanh else '')
    page = re.sub(r'<style ' + re.escape(MARK) + r'>.*?</style>', lambda m: f'<style {MARK}>{css}</style>', page, count=1, flags=re.S)
    page = page.replace(OLD_FONT_LINK, FONT_LINK.split('crossorigin>')[1])
    page = re.sub(r'<script id="brand-2027-contrast">.*?</script>', lambda m: LEAF_JS, page, count=1, flags=re.S)
    return page.replace(FRAUNCES, '')


def apply(page, nha_xanh=False):
    if MARK in page:
        return refresh(page, nha_xanh)
    page = re.sub(r'<img class="solaron-logo" src="/assets/SOLARON_Primary_2400px\.png"[^>]*>', LOGO_PRIMARY, page)
    page = re.sub(r'<img class="solaron-logo" src="/assets/SOLARON_White_2400px\(1\)\.png"[^>]*>', LOGO_REVERSE, page)
    # old uppercase logo embedded as a data URI (Nhà xanh brochure)
    page = re.sub(r'<img src="data:image/svg\+xml;base64,[A-Za-z0-9+/=]+" alt="SolarOn" width="150" height="33">',
                  '<img src="/assets/brand/solaron_Logo_Primary_web.svg" alt="SolarOn" width="150" height="33" style="width:150px;height:auto">', page)
    page = re.sub(r'<link rel="(?:shortcut )?icon"[^>]*>', '', page).replace(FRAUNCES, '')
    if nha_xanh:
        page = remap_styles(page, NHA_XANH_MAP)
    css = COMMON_CSS + (NHA_XANH_CSS if nha_xanh else '')
    page = page.replace('</head>', FONT_LINK + ICONS + f'<style {MARK}>{css}</style></head>', 1)
    i = page.rfind('</body>')
    if i > -1:
        page = page[:i] + LEAF_JS + page[i:]
    return brand_name(page)


def run_all(target):
    target = Path(target)
    n = 0
    for f in target.rglob('*.html'):
        if '/api/' in str(f):
            continue
        s = f.read_text(encoding='utf-8')
        out = apply(s, nha_xanh=(f.name == 'nha-xanh.html'))
        if out != s:
            f.write_text(out, encoding='utf-8')
            n += 1
    for f in (target / 'llms.txt', ):
        if f.exists():
            f.write_text(brand_name(f.read_text(encoding='utf-8')), encoding='utf-8')
    return n


if __name__ == '__main__':
    print(run_all(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'output/SOLARON_SEO_Production'))
