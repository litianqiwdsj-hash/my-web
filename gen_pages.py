# -*- coding: utf-8 -*-
"""生成 CtW.web 的独立内容页（游戏厂商页 + 新闻页）。
共享模板 + 每页数据，各页用各自主题色。以后加页只改 PAGES。
"""
import json, os

OUT_DIR = r'E:\web v2,0'

TEMPLATE = r'''<!DOCTYPE html>
<html lang="ja" id="htmlRoot">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{{TITLE_JA}}</title>
<meta name="description" content="{{DESC_JA}}">
<meta name="keywords" content="{{KEYWORDS}}">
<meta name="author" content="CtW.web">
<meta name="theme-color" content="{{C1}}">
<link rel="canonical" href="https://webctwguid.com/{{FILE}}">

<meta property="og:type" content="{{OGTYPE}}">
<meta property="og:site_name" content="CtW.web">
<meta property="og:locale" content="ja_JP">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:title" content="{{TITLE_JA}}">
<meta property="og:description" content="{{DESC_JA}}">
<meta property="og:image" content="{{OGIMAGE}}">
<meta property="og:url" content="https://webctwguid.com/{{FILE}}">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{TITLE_JA}}">
<meta name="twitter:description" content="{{DESC_JA}}">
<meta name="twitter:image" content="{{OGIMAGE}}">

<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<script type="application/ld+json">{{JSONLD}}</script>
<style>
:root{
  --accent:{{C1}}; --accent-dark:{{C2}}; --accent-light:{{C3}};
  --text:#1a1a2e; --muted:#6b7280; --border:#e8ecf4; --bg:#f4f6fb; --card:#ffffff;
}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Helvetica Neue','Hiragino Sans','Yu Gothic',Arial,sans-serif;line-height:1.85;color:var(--text);background:var(--bg)}
a{color:var(--accent-dark)}
img{max-width:100%}

.g-bar{background:#fff;border-bottom:1px solid var(--border);position:sticky;top:0;z-index:50}
.g-bar-inner{max-width:820px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.g-back{display:inline-flex;align-items:center;gap:8px;text-decoration:none;color:var(--muted);font-size:14px;font-weight:500}
.g-back:hover{color:var(--accent-dark)}
.lang-switch{display:flex;align-items:center;background:var(--bg);border:1px solid var(--border);border-radius:20px;padding:3px;gap:2px}
.x-link{width:30px;height:30px;border-radius:9px;background:#0f1419;color:#fff;display:inline-flex;align-items:center;justify-content:center;flex-shrink:0;text-decoration:none;transition:background .2s,transform .2s}
.x-link:hover{background:#000;transform:translateY(-1px)}
.x-link svg{width:13px;height:13px;display:block}
.header-right{display:flex;align-items:center;gap:9px;flex-shrink:0}
.lang-btn{padding:5px 13px;border-radius:16px;border:none;background:transparent;font-size:13px;font-weight:600;color:var(--muted);cursor:pointer;line-height:1}
.lang-btn.active{background:var(--accent);color:#fff}

.g-hero{background:linear-gradient(135deg,{{C1}} 0%,{{C2}} 100%);color:#fff;padding:38px 20px 32px}
.g-hero-inner{max-width:820px;margin:0 auto}
.g-tag{display:inline-block;background:rgba(255,255,255,0.2);color:#fff;font-size:12px;font-weight:600;padding:4px 12px;border-radius:20px;margin-bottom:12px}
.g-hero h1{font-size:clamp(20px,3.6vw,28px);font-weight:800;line-height:1.45;margin-bottom:10px}
.g-hero .g-sub{font-size:14px;color:rgba(255,255,255,0.88);max-width:660px}
.g-meta{display:flex;gap:18px;flex-wrap:wrap;margin-top:16px;font-size:13px;color:rgba(255,255,255,0.88)}
.g-meta a{color:#fff;text-decoration:underline}
.g-meta i{opacity:0.8;margin-right:5px}

.g-wrap{max-width:820px;margin:0 auto;padding:28px 20px 60px}
.g-body{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:26px 28px;box-shadow:0 2px 8px rgba(0,0,0,0.05)}
.g-body .lead{font-size:15px;color:#374151;margin-bottom:20px}
.g-body p{font-size:15px;color:#374151;margin-bottom:12px}
.g-body strong{color:var(--text);font-weight:700}
.g-body h4{font-size:17px;font-weight:700;color:var(--accent-dark);margin:26px 0 12px}
.g-body h4:first-child{margin-top:0}
.g-body ul.feat{margin:0 0 14px;padding-left:1.35em}
.g-body ul.feat li{font-size:15px;color:#374151;margin-bottom:7px}

/* game card */
.gcard{display:flex;gap:14px;align-items:center;padding:14px;border:1px solid var(--border);border-radius:12px;margin-bottom:12px;background:#fcfdff}
.gcard-ic{width:56px;height:56px;border-radius:13px;object-fit:cover;flex-shrink:0;background:var(--border)}
.gcard-info{flex:1;min-width:0}
.gcard-name{font-size:15px;font-weight:700;margin-bottom:7px}
.gcard-links{display:flex;gap:8px;flex-wrap:wrap}
.gbtn{display:inline-flex;align-items:center;gap:6px;padding:7px 13px;border-radius:8px;font-size:12.5px;font-weight:600;text-decoration:none;transition:filter .2s}
.gbtn:hover{filter:brightness(0.94)}
.gbtn-bili{background:#00a1d6;color:#fff}
.gbtn-shop{background:var(--accent-light);color:var(--accent-dark)}

/* note / highlight */
.note-box{margin:20px 0;padding:14px 16px;background:var(--accent-light);border-radius:8px;border-left:3px solid var(--accent);font-size:14px;color:#334155}
.news-highlight-box{background:var(--accent-light);border-left:3px solid var(--accent);border-radius:0 8px 8px 0;padding:12px 16px;margin:16px 0;font-size:14px;color:#334155;line-height:1.9}
.art-img{width:100%;border-radius:12px;margin:6px 0 18px;display:block;box-shadow:0 2px 12px rgba(0,0,0,0.10);cursor:zoom-in}
.ext-btn{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border-radius:10px;color:#fff;text-decoration:none;font-weight:600;font-size:14px;margin:4px 6px 4px 0}
.byline{font-size:13px;color:var(--muted);margin-top:22px}

.g-cta{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:22px 24px;margin-top:22px;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,0.05)}
.g-cta h3{font-size:16px;font-weight:700;margin-bottom:8px}
.g-cta p{font-size:14px;color:var(--muted);margin-bottom:14px}
.g-cta a{display:inline-flex;align-items:center;gap:8px;padding:11px 20px;border-radius:10px;text-decoration:none;font-weight:600;font-size:14px;margin:4px}
.g-cta .b-main{background:linear-gradient(135deg,var(--accent),var(--accent-dark));color:#fff}
.g-cta .b-list{background:var(--accent-light);color:var(--accent-dark)}

.g-foot{background:#1a1a2e;color:rgba(255,255,255,0.7);padding:26px 20px;text-align:center;font-size:13px}
.g-foot a{color:#fff;text-decoration:none;margin:0 8px}
.g-foot a:hover{text-decoration:underline}

.zoom-mask{position:fixed;inset:0;background:rgba(15,15,30,0.85);display:none;align-items:center;justify-content:center;z-index:200;padding:24px;cursor:zoom-out}
.zoom-mask img{max-width:96%;max-height:92%;border-radius:8px}
.zoom-mask.show{display:flex}

@media(max-width:520px){
  .g-body{padding:20px 18px}
  .gcard{flex-direction:column;align-items:flex-start}
  .g-meta{gap:12px}
}
.faq-item{padding:13px 0;border-bottom:1px solid var(--border)}
.faq-item:last-child{border-bottom:none}
.faq-q{font-weight:700;font-size:14.5px;color:var(--accent-dark);margin-bottom:6px}
.faq-a{font-size:14.5px;color:#374151;margin:0}
.rel-box{margin-top:26px;padding-top:18px;border-top:1px solid var(--border)}
.rel-box h4{font-size:14px;font-weight:700;color:var(--accent-dark);margin:0 0 10px}
.rel-box ul{list-style:none;padding:0;margin:0}
.rel-box li{margin-bottom:8px}
.rel-box a{font-size:14px;font-weight:600;color:var(--accent-dark);text-decoration:none}
.rel-box a:hover{text-decoration:underline}
.rel-ar{color:var(--accent);font-weight:700;margin-right:6px}
</style>
</head>
<body>

<header class="g-bar">
  <div class="g-bar-inner">
    <a href="index.html" class="g-back"><i class="fas fa-arrow-left"></i> <span data-i18n="back">ホームに戻る</span></a>
    <div class="header-right">
    <div class="lang-switch">
      <button class="lang-btn active" data-lang="ja">JA</button>
      <button class="lang-btn" data-lang="en">EN</button>
    </div>
    <a class="x-link" href="https://x.com/webctwguid" target="_blank" rel="noopener noreferrer" aria-label="X（旧Twitter）" title="X（旧Twitter）"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg></a>
    </div>
  </div>
</header>

<div class="g-hero">
  <div class="g-hero-inner">
    <span class="g-tag" data-i18n="tag">{{TAG_JA}}</span>
    <h1 data-i18n="h1">{{H1_JA}}</h1>
    <p class="g-sub" data-i18n="sub">{{SUB_JA}}</p>
    <div class="g-meta">
      {{META_HTML}}
    </div>
  </div>
</div>

<div class="g-wrap">
  <div class="lang ja">
    <article class="g-body">
{{CONTENT_JA}}
{{RELATED_JA}}
    </article>
  </div>
  <div class="lang en" style="display:none">
    <article class="g-body">
{{CONTENT_EN}}
{{RELATED_EN}}
    </article>
  </div>

  <div class="g-cta">
    <h3 data-i18n="cta_h">{{CTA_H_JA}}</h3>
    <p data-i18n="cta_p">{{CTA_P_JA}}</p>
    <a class="b-main" href="index.html#about"><i class="fas fa-info-circle"></i> <span data-i18n="cta_about">サイト紹介を見る</span></a>
    <a class="b-list" href="index.html"><i class="fas fa-home"></i> <span data-i18n="cta_home">ホームに戻る</span></a>
  </div>
</div>

<footer class="g-foot">
  <div><a href="index.html">ホーム / Home</a><a href="bilibili-guide.html">Bilibili ガイド</a><a href="phones.html">スマホ比較</a></div>
  <p style="margin-top:10px;">&copy; <span id="year"></span> CtW.web — 中国文化の対外発信を目的として運営</p>
</footer>

<div class="zoom-mask" id="zoomMask"><img src="" alt="" id="zoomImg"></div>

<script>
const I18N = {{I18N_JSON}};

const LANG_KEY = 'ctw_lang';
function readSavedLang(){ try { return localStorage.getItem(LANG_KEY) || 'ja'; } catch(e){ return 'ja'; } }
function saveLang(l){ try { localStorage.setItem(LANG_KEY, l); } catch(e){} }

function applyLang(lang){
  const t = I18N[lang] || I18N.ja;
  document.getElementById('htmlRoot').setAttribute('lang', lang === 'en' ? 'en' : 'ja');
  document.title = t.doc_title;
  document.querySelectorAll('[data-i18n]').forEach(el => {
    const k = el.getAttribute('data-i18n');
    if (t[k] !== undefined) el.textContent = t[k];
  });
  document.querySelectorAll('.lang').forEach(el => {
    el.style.display = el.classList.contains(lang) ? '' : 'none';
  });
  document.querySelectorAll('.lang-btn').forEach(b => {
    b.classList.toggle('active', b.getAttribute('data-lang') === lang);
  });
}

document.getElementById('year').textContent = new Date().getFullYear();
applyLang(readSavedLang());

document.querySelectorAll('.lang-btn').forEach(btn => {
  btn.addEventListener('click', function(){
    const l = this.getAttribute('data-lang');
    applyLang(l); saveLang(l);
  });
});

const zm = document.getElementById('zoomMask');
const zi = document.getElementById('zoomImg');
document.querySelectorAll('.g-body img').forEach(img => {
  img.addEventListener('click', () => { zi.src = img.src; zi.alt = img.alt; zm.classList.add('show'); });
});
zm.addEventListener('click', () => zm.classList.remove('show'));
document.addEventListener('keydown', e => { if (e.key === 'Escape') zm.classList.remove('show'); });
</script>
<!-- ===== CtW.web feedback entry ===== -->
<style>
.fb-entry{position:fixed;right:28px;bottom:28px;display:inline-flex;align-items:center;padding:12px 19px;background:#fff;color:#e53935;border:1.5px solid #e53935;border-radius:999px;font-size:13.5px;font-weight:700;line-height:1;cursor:pointer;box-shadow:0 6px 20px rgba(0,0,0,.13);z-index:997;transition:transform .2s,box-shadow .2s,background .2s;white-space:nowrap;font-family:inherit;text-decoration:none}
.fb-entry:hover{transform:translateY(-3px);box-shadow:0 10px 26px rgba(229,57,53,.28);background:#fff6f6}
.fb-entry.up{bottom:152px}
.fb-mask{position:fixed;inset:0;background:rgba(15,15,30,.62);display:none;align-items:center;justify-content:center;padding:20px;z-index:9800}
.fb-mask.show{display:flex}
.fb-card{background:#fff;border-radius:16px;width:100%;max-width:420px;max-height:88vh;overflow:auto;box-shadow:0 18px 50px rgba(0,0,0,.3);text-align:left}
.fb-head{padding:17px 20px 14px;border-bottom:1px solid #e8ecf4;display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.fb-head h3{font-size:16px;font-weight:700;color:#1a1a2e;margin:0;font-family:inherit}
.fb-x{border:none;background:#f1f3f8;color:#6b7280;width:28px;height:28px;border-radius:50%;cursor:pointer;font-size:13px;flex:0 0 auto;line-height:1;font-family:inherit}
.fb-x:hover{background:#e4e8f0;color:#1a1a2e}
.fb-body{padding:18px 20px 22px}
.fb-lbl{font-size:13.5px;font-weight:700;color:#1a1a2e;margin:0 0 5px}
.fb-txt{font-size:12.5px;color:#6b7280;line-height:1.75;margin:0 0 13px}
.fb-btn{display:block;width:100%;padding:13px;border-radius:10px;background:linear-gradient(135deg,#e53935,#ff6b6b);color:#fff;font-size:14px;font-weight:700;text-align:center;text-decoration:none;box-sizing:border-box}
.fb-btn:hover{filter:brightness(1.05)}
.fb-div{border-top:1px solid #e8ecf4;margin:20px 0}
.fb-mail{display:block;text-align:center;font-size:13.5px;font-weight:700;color:#e53935;text-decoration:none;word-break:break-all;background:#fff6f6;border:1px solid rgba(229,57,53,.25);border-radius:10px;padding:12px}
.fb-mail:hover{background:#ffeded}
@media(max-width:480px){.fb-entry{right:14px;bottom:14px;padding:10px 16px;font-size:12.5px}.fb-entry.up{bottom:134px}.fb-card{max-height:92vh}}
</style>
<a class="fb-entry" id="fbEntry" href="https://forms.gle/F2fCfzX7r4ZD7ujH9" target="_blank" rel="noopener" title="ご意見・ご要望"><span id="fbEntryLabel">ご意見</span></a>
<div class="fb-mask" id="fbMask" role="dialog" aria-modal="true" aria-labelledby="fbTitle">
<div class="fb-card">
<div class="fb-head"><h3 id="fbTitle">ご意見・ご要望</h3><button class="fb-x" id="fbClose" type="button" aria-label="閉じる">&#10005;</button></div>
<div class="fb-body">
<p class="fb-lbl" id="fbL1"></p>
<p class="fb-txt" id="fbT1"></p>
<a class="fb-btn" id="fbBtn" href="https://forms.gle/F2fCfzX7r4ZD7ujH9" target="_blank" rel="noopener"></a>
<div class="fb-div"></div>
<p class="fb-lbl" id="fbL2"></p>
<p class="fb-txt" id="fbT2"></p>
<a class="fb-mail" href="mailto:tuiochi@petalmail.com">tuiochi@petalmail.com</a>
</div>
</div>
</div>
<script>
(function(){
var FB_SURVEY_URL='https://forms.gle/F2fCfzX7r4ZD7ujH9';
var FB_EMAIL='tuiochi@petalmail.com';
var T={
 ja:{lab:'ご意見',tip:'ご意見・ご要望',title:'ご意見・ご要望',
  l1:'短いご意見はアンケートで',t1:'1分ほどで送れるフォームです。下のボタンからどうぞ。',b:'アンケートに答える',
  l2:'長文のご意見・詳しいご指摘',t2:'内容の誤りや詳しいご指摘など、長くなる場合はメールでお願いします。'},
 en:{lab:'Feedback',tip:'Feedback / requests',title:'Feedback',
  l1:'Short feedback — use the form',t1:'It takes about a minute. Use the button below.',b:'Open the form',
  l2:'Longer feedback or detailed notes',t2:'For corrections or anything detailed, please email us.'}
};
function lang(){try{return localStorage.getItem('ctw_lang')==='en'?'en':'ja'}catch(e){return 'ja'}}
var entry=document.getElementById('fbEntry'),mask=document.getElementById('fbMask');
if(!entry||!mask)return;
if(document.getElementById('phoneFab')){entry.className+=' up'}
function set(id,txt){var e=document.getElementById(id);if(e)e.textContent=txt}
var cur=null;
function render(){
 var lg=lang();if(lg===cur)return;cur=lg;var L=T[lg];
 set('fbEntryLabel',L.lab);entry.title=L.tip;set('fbTitle',L.title);
 set('fbL1',L.l1);set('fbT1',L.t1);set('fbL2',L.l2);set('fbT2',L.t2);
 var b=document.getElementById('fbBtn');if(b){b.textContent=L.b;b.href=FB_SURVEY_URL}
}
function open(){render();mask.classList.add('show')}
function close(){mask.classList.remove('show')}
entry.addEventListener('click',function(e){e.preventDefault();open()});
document.getElementById('fbClose').addEventListener('click',close);
mask.addEventListener('click',function(e){if(e.target===mask)close()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
render();
})();
</script>
<!-- ===== /CtW.web feedback entry ===== -->
</body>
</html>
'''


def gcard(icon, name, bili, bili_label, shop, shop_label):
    return f'''      <div class="gcard">
        <img class="gcard-ic" src="{icon}" alt="{name}" onerror="this.style.display='none'">
        <div class="gcard-info">
          <div class="gcard-name">{name}</div>
          <div class="gcard-links">
            <a class="gbtn gbtn-bili" href="{bili}" target="_blank" rel="noopener"><i class="fab fa-bilibili"></i> {bili_label}</a>
            <a class="gbtn gbtn-shop" href="{shop}" target="_blank" rel="noopener"><i class="fas fa-shopping-bag"></i> {shop_label}</a>
          </div>
        </div>
      </div>'''


GAMES = {
    'mihoyo': [
        ('genshin.png', '原神', 'Genshin Impact', 'https://space.bilibili.com/401742377',
         'https://www.mihoyogift.com', 'miHoYo公式グッズ', 'miHoYo Official Merch'),
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/HonkaiStarRailIcon.png', '崩壊：スターレイル', 'Honkai: Star Rail',
         'https://space.bilibili.com/1340190821', 'https://www.mihoyogift.com', 'miHoYo公式グッズ', 'miHoYo Official Merch'),
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/ZZZ%20miYoYo%20logo.jpg', 'ゼンレスゾーンゼロ', 'Zenless Zone Zero',
         'https://space.bilibili.com/1636034895', 'https://www.mihoyogift.com', 'miHoYo公式グッズ', 'miHoYo Official Merch'),
    ],
    'kuro': [
        ('https://img.tapimg.com/market/images/98aafaa86349a5fee8beea6928b7f140.png/appicon', '鳴潮', 'Wuthering Waves',
         'https://space.bilibili.com/1955897084',
         'https://kurogames.tmall.com', '公式グッズ', 'Official Merch'),
        ('OADD2.jpg', '戦双帕弥什', 'Punishing: Gray Raven',
         'https://live.bilibili.com/21242511', 'https://kurogames.tmall.com', '公式グッズ', 'Official Merch'),
    ],
    'hypergryph': [
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/ArknightsAppIcon.png', '明日方舟', 'Arknights',
         'https://space.bilibili.com/161775300', 'https://mingrifangzhou.tmall.com', '公式グッズ', 'Official Merch'),
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/ArknightsEndfieldAppIcon.png', '明日方舟：終末地', 'Arknights: Endfield',
         'https://space.bilibili.com/1265652806', 'https://arknightsendfieldyx.tmall.com', '公式グッズ', 'Official Merch'),
    ],
    'ananta': [
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/YH%20APP.png', '異環', 'Ananta (NTE)',
         'https://space.bilibili.com/3546636978489848', 'https://yh.wanmei.com/', '公式サイト', 'Official Website'),
    ],
    'mica': [
        ('https://commons.moegirl.org.cn/zh/Special:FilePath/Gfzf%20Logo%20CHS.png', '少女前線2：追放', "Girls' Frontline 2: Exilium",
         'https://space.bilibili.com/401315197', 'https://girlsfrontline.tmall.com', '公式グッズ', 'Official Merch'),
    ],
}

BILI_NOTE_JA = '中国のBilibiliを視聴・フォローするにはアカウントが必要です。詳しい手順は<a href="bilibili-guide.html">Bilibiliの登録方法</a>をご覧ください。'
BILI_NOTE_EN = 'Watching or following on China\'s Bilibili requires an account. See <a href="bilibili-guide.html">how to register a Bilibili account</a> for the steps.'


def game_content(key, intro_ja, intro_en):
    games = GAMES[key]
    ja = [f'      <p class="lead">{intro_ja}</p>']
    en = [f'      <p class="lead">{intro_en}</p>']
    for icon, nja, nen, bili, shop, slja, slen in games:
        ja.append(gcard(icon, nja, bili, 'Bilibili公式', shop, slja))
        en.append(gcard(icon, nen, bili, 'Bilibili Official', shop, slen))
    ja.append(f'      <p class="note-box">{BILI_NOTE_JA}</p>')
    en.append(f'      <p class="note-box">{BILI_NOTE_EN}</p>')
    return '\n'.join(ja), '\n'.join(en)


# ---------- 游戏页数据 ----------
GAME_PAGES = [
    dict(file='game-mihoyo.html', c1='#4f6bd8', c2='#3a4fb3', c3='#eceffd', ogtype='article',
         title_ja='miHoYo（米哈游）の中国公式Bilibiliとグッズ入手ガイド｜原神・星鉄・ゼンゼロ | CtW.web',
         desc_ja='miHoYo（米哈游）の中国公式Bilibiliアカウントと公式グッズの入手先をまとめました。原神・崩壊：スターレイル・ゼンレスゾーンゼロの中国公式情報へアクセスできます。',
         keywords='miHoYo,米哈游,原神,崩壊スターレイル,ゼンレスゾーンゼロ,中国版,Bilibili,公式グッズ,中国ゲーム',
         tag_ja='ゲームスタジオ', tag_en='Game Studio',
         h1_ja='miHoYo（米哈游）中国公式ガイド', h1_en='miHoYo — Official China Guide',
         sub_ja='原神・崩壊：スターレイル・ゼンレスゾーンゼロの中国公式Bilibiliアカウントと、公式グッズの入手先をまとめました。',
         sub_en='Official Bilibili accounts and merchandise sources for Genshin Impact, Honkai: Star Rail and Zenless Zone Zero.',
         m1_ja='更新日：2026年9月15日', m1_en='Updated: September 15, 2026',
         site='https://www.mihoyo.com/', site_ja='miHoYo公式サイト', site_en='miHoYo Official Site',
         key='mihoyo',
         intro_ja='miHoYo（米哈游）は上海を拠点とする中国のゲームスタジオで、『原神』『崩壊：スターレイル』『ゼンレスゾーンゼロ』など世界的なヒット作で知られています。ここでは各タイトルの<b>中国公式Bilibiliアカウント</b>と<b>公式グッズ</b>の入手先をまとめました。',
         intro_en='miHoYo is a Shanghai-based Chinese game studio known for global hits such as Genshin Impact, Honkai: Star Rail and Zenless Zone Zero. Below are the official China Bilibili accounts and merchandise sources for each title.',
         ),
    dict(file='game-kuro.html', c1='#0ea5b7', c2='#0a7d8c', c3='#e3f7f9', ogtype='article',
         title_ja='KURO GAMES（庫洛）の中国公式Bilibiliとグッズガイド｜鳴潮・戦双パミッシュ | CtW.web',
         desc_ja='KURO GAMES（庫洛遊戲）の中国公式Bilibiliアカウントと公式グッズの入手先。鳴潮（Wuthering Waves）・戦双帕弥什（PGR）の中国公式情報をまとめました。',
         keywords='KURO GAMES,庫洛,鳴潮,Wuthering Waves,戦双パミッシュ,中国版,Bilibili,公式グッズ,中国ゲーム',
         tag_ja='ゲームスタジオ', tag_en='Game Studio',
         h1_ja='KURO GAMES（庫洛）中国公式ガイド', h1_en='KURO GAMES — Official China Guide',
         sub_ja='鳴潮・戦双帕弥什の中国公式Bilibiliアカウントと、公式グッズの入手先をまとめました。',
         sub_en='Official Bilibili accounts and merchandise sources for Wuthering Waves and Punishing: Gray Raven.',
         m1_ja='更新日：2026年9月15日', m1_en='Updated: September 15, 2026',
         site='https://www.kurogames.com/', site_ja='KURO GAMES公式サイト', site_en='KURO GAMES Official Site',
         key='kuro',
         intro_ja='KURO GAMES（庫洛遊戲）は中国のゲームスタジオで、オープンワールドアクションRPG『鳴潮』と『戦双帕弥什（PGR）』を手がけています。中国公式のBilibiliアカウントと公式グッズの入手先をまとめました。',
         intro_en='KURO GAMES is a Chinese game studio behind the open-world action RPG Wuthering Waves and Punishing: Gray Raven. Here are the official Bilibili accounts and merchandise sources.',
         ),
    dict(file='game-hypergryph.html', c1='#e07b2a', c2='#b85f1a', c3='#fdf1e3', ogtype='article',
         title_ja='Hypergryph（鷹角網絡）の中国公式ガイド｜明日方舟・終末地のBilibiliとグッズ | CtW.web',
         desc_ja='Hypergryph（鷹角網絡）の中国公式Bilibiliアカウントと公式グッズの入手先。明日方舟（Arknights）と明日方舟：終末地（Endfield）の中国公式情報をまとめました。',
         keywords='Hypergryph,鷹角網絡,明日方舟,アークナイツ,終末地,Endfield,中国版,Bilibili,公式グッズ',
         tag_ja='ゲームスタジオ', tag_en='Game Studio',
         h1_ja='Hypergryph（鷹角網絡）中国公式ガイド', h1_en='Hypergryph — Official China Guide',
         sub_ja='明日方舟・明日方舟：終末地の中国公式Bilibiliアカウントと、公式グッズの入手先をまとめました。',
         sub_en='Official Bilibili accounts and merchandise sources for Arknights and Arknights: Endfield.',
         m1_ja='更新日：2026年9月15日', m1_en='Updated: September 15, 2026',
         site='https://www.hypergryph.com/', site_ja='Hypergryph公式サイト', site_en='Hypergryph Official Site',
         key='hypergryph',
         intro_ja='Hypergryph（鷹角網絡）は上海のゲームスタジオで、タワーディフェンスRPG『明日方舟』とその新作『明日方舟：終末地』で知られています。中国公式のBilibiliアカウントと公式グッズの入手先をまとめました。',
         intro_en='Hypergryph is a Shanghai-based studio known for the tower-defense RPG Arknights and its new title Arknights: Endfield. Here are the official Bilibili accounts and merchandise sources.',
         ),
    dict(file='game-ananta.html', c1='#8b5cf6', c2='#6d28d9', c3='#f2ecfe', ogtype='article',
         title_ja='異環（Ananta / NTE）中国公式ガイド｜Bilibili公式と公式サイト | CtW.web',
         desc_ja='『異環（Ananta / NTE）』の中国公式Bilibiliアカウントと公式サイト。超自然都市を舞台にしたオープンワールドRPGの中国公式情報へアクセスできます。',
         keywords='異環,Ananta,NTE,中国ゲーム,新作,オープンワールド,Bilibili,公式,中国版',
         tag_ja='ゲーム', tag_en='Game',
         h1_ja='異環（Ananta / NTE）中国公式ガイド', h1_en='Ananta (NTE) — Official China Guide',
         sub_ja='超自然都市オープンワールドRPG『異環』の中国公式Bilibiliアカウントと公式サイトをまとめました。',
         sub_en='Official Bilibili account and website for the supernatural urban open-world RPG Ananta (NTE).',
         m1_ja='更新日：2026年9月15日', m1_en='Updated: September 15, 2026',
         site='https://yh.wanmei.com/', site_ja='公式サイト', site_en='Official Site',
         key='ananta',
         intro_ja='『異環（Ananta / NTE）』は、超自然現象が日常に溶け込んだ近未来都市を舞台にしたオープンワールドRPGです。中国公式のBilibiliアカウントと公式サイトを掲載しています。',
         intro_en='Ananta (NTE) is an open-world RPG set in a near-future city where supernatural phenomena blend into daily life. This page links the official China Bilibili account and website.',
         ),
    dict(file='game-mica.html', c1='#b4436c', c2='#8e2f52', c3='#fbeaf1', ogtype='article',
         title_ja='散爆網絡（MICA Team）中国公式ガイド｜少女前線2：追放のBilibiliとグッズ | CtW.web',
         desc_ja='散爆網絡（MICA Team / Sunborn）の中国公式Bilibiliアカウントと公式グッズの入手先。少女前線2：追放（GFL2）の中国公式情報をまとめました。',
         keywords='MICA Team,散爆網絡,Sunborn,少女前線2,ドルフロ2,GFL2,中国版,Bilibili,公式グッズ',
         tag_ja='ゲームスタジオ', tag_en='Game Studio',
         h1_ja='散爆網絡（MICA Team）中国公式ガイド', h1_en='MICA Team — Official China Guide',
         sub_ja='少女前線2：追放の中国公式Bilibiliアカウントと、公式グッズの入手先をまとめました。',
         sub_en='Official Bilibili account and merchandise sources for Girls\u2019 Frontline 2: Exilium.',
         m1_ja='更新日：2026年9月15日', m1_en='Updated: September 15, 2026',
         site='https://gf2.sunborngame.com/', site_ja='公式サイト', site_en='Official Site',
         key='mica',
         intro_ja='散爆網絡（MICA Team / Sunborn）は中国のゲームスタジオで、『少女前線2：追放』を手がけています。中国公式のBilibiliアカウントと公式グッズの入手先をまとめました。',
         intro_en='Sunborn Network (MICA Team) is a Chinese studio behind Girls\u2019 Frontline 2: Exilium. Here are the official Bilibili account and merchandise sources.',
         ),
]


# ---------- 新闻页数据 ----------
NEWS_PAGES = [
    dict(file='news-endfield-echoes.html', c1='#a97b12', c2='#8a640e', c3='#fdf6e6', ogtype='article', date='2026-12-08',
         updated='2026-12-08',
         title_ja='明日方舟：終末地 特別公演「镌宇留声」開催｜上海・2027年1月 | CtW.web',
         desc_ja='『明日方舟：終末地』の特別公演「镌宇留声（ENDFIELD ECHOES）」が2027年1月1日〜3日に上海で開催。全6公演・各公演同一内容。チケットはBilibiliアプリ限定で、第一次販売は全体の40%です。',
         keywords='終末地,ENDFIELD ECHOES,镌宇留声,コンサート,上海,明日方舟,Arknights Endfield,チケット,Bilibili',
         tag_ja='ニュース', tag_en='News',
         h1_ja='明日方舟：終末地 特別公演「镌宇留声」開催',
         h1_en='Arknights: Endfield Special Concert \u201cENDFIELD ECHOES\u201d',
         sub_ja='上海・世博展覧館 H1館にて、2027年1月1日から3日間、全6公演。',
         sub_en='Six performances over three days at Shanghai World Expo Exhibition & Convention Center, Hall H1.',
         m1_ja='チケット：Bilibiliアプリのみ', m1_en='Tickets: Bilibili app only',
         m2_ja='2027.01.01 - 2027.01.03', m2_en='2027.01.01 - 2027.01.03',
         ogimage='efmusic.jpg',
         ),
    dict(file='news-wuwatappo.html', c1='#16a085', c2='#0f7f68', c3='#e6f6f1', ogtype='article', date='2026-10-27',
         updated='2026-12-01',
         title_ja='鳴潮「Wuwa Tappo」ダウンロード方法・遊び方｜中国版/国際版 | CtW.web',
         desc_ja='鳴潮（Wuthering Waves）のデスクトップマスコット「Wuwa Tappo」のダウンロード方法と遊び方。全キャラクター収録・無料。中国版と国際版（日本向け）の配布ページ、キャラクターの入手方法をまとめました。',
         keywords='Wuwa Tappo,wuwa tappo ダウンロード,鳴潮,デスクトップマスコット,遊び方,無料,国際版,中国版,Wuthering Waves,KURO GAMES',
         tag_ja='ニュース', tag_en='News',
         h1_ja='鳴潮 デスクトップマスコット「Wuwa Tappo」配信開始',
         h1_en='Wuthering Waves Desktop Pet \u201cWuwa Tappo\u201d Now Available',
         sub_ja='『鳴潮』のキャラクターたちが、デスクトップの上で動き出します。',
         sub_en='Wuthering Waves characters now live right on your desktop.',
         m1_ja='提供：KURO GAMES', m1_en='Provider: KURO GAMES',
         m2_ja='常設', m2_en='Always available',
         ogimage='wuwatappo.jpg',
         faq_ja=[('キャラクターはどうやって入手しますか？',
                  'マウスやキーボードの操作が累計1,000回に達するごとに宝箱を1個獲得でき、宝箱からランダムにキャラクターが出現します。宝箱の獲得には30分のクールダウンがあります。'),
                 ('どのキャラクターが収録されていますか？',
                  'ゲーム本編に登場する全キャラクターのデスクトップ用アバターが収録されています。'),
                 ('料金はかかりますか？',
                  '無料で配布されています。')],
         faq_en=[('How do I unlock characters?',
                  'For every cumulative 1,000 mouse or keyboard inputs you receive one chest, which contains a random character. Obtaining a chest has a 30-minute cooldown.'),
                 ('Which characters are included?',
                  'Desktop avatars of every character that appears in the game are included.'),
                 ('Is it free?',
                  'It is distributed free of charge.')],
         ),
    dict(file='news-endfield-uniqlo.html', c1='#e0453a', c2='#b5342c', c3='#fdecea', ogtype='article', date='2026-09-01',
         title_ja='明日方舟：終末地 × UNIQLO コラボ開催中｜中国公式情報 | CtW.web',
         desc_ja='『明日方舟：終末地（Arknights: Endfield）』と UNIQLO のコラボが開催中。期間は1年間。公式Weibo投稿・デザイン特設サイトへのリンクをまとめました。',
         keywords='終末地,ユニクロ,UNIQLO,コラボ,明日方舟,Arknights Endfield,中国公式,Weibo',
         tag_ja='ニュース', tag_en='News',
         h1_ja='明日方舟：終末地 × UNIQLO コラボ開催中', h1_en='Arknights: Endfield x UNIQLO Collaboration Now Live',
         sub_ja='『明日方舟：終末地』と UNIQLO のコラボレーションが開催中。期間は1年間です。',
         sub_en='The Arknights: Endfield x UNIQLO collaboration is now live for one full year.',
         m1_ja='プラットフォーム：Weibo', m1_en='Platform: Weibo',
         m2_ja='2026.09.01', m2_en='2026.09.01',
         ),
    dict(file='news-wuthering-concert.html', c1='#0ea5b7', c2='#0a7d8c', c3='#e3f7f9', ogtype='article',
         title_ja='鳴潮「新世界へ」ライブコンサート Bilibili独占配信｜中国公式情報 | CtW.web',
         desc_ja='鳴潮（Wuthering Waves）のライブコンサート「致予新世界」がBilibiliにて独占配信中。いつでもフル回放を視聴できます。公式リンクをまとめました。',
         keywords='鳴潮,Wuthering Waves,ライブ,コンサート,致予新世界,Bilibili,独占配信,中国公式',
         tag_ja='ニュース', tag_en='News',
         h1_ja='鳴潮「新世界へ」ライブコンサート 独占配信中', h1_en='Wuthering Waves Concert Now Exclusive on Bilibili',
         sub_ja='鳴潮のライブコンサート「致予新世界」がBilibiliにて独占配信中です。',
         sub_en='The Wuthering Waves live concert "To the New World" is now exclusively on Bilibili.',
         m1_ja='プラットフォーム：Bilibili', m1_en='Platform: Bilibili',
         m2_ja='常設配信', m2_en='Always available',
         ),
    dict(file='news-lawson-ananta.html', c1='#0d5ea8', c2='#0a4379', c3='#e8f2fb', ogtype='article', date='2026-10-12',
         title_ja='ローソン × 異環 コラボ開催中｜中国公式情報 | CtW.web',
         desc_ja='中国のローソン（LAWSON／罗森）と『異環（アナンタ / Ananta）』のコラボが開催中。期間は2026年10月12日〜2027年1月3日。公式のお知らせへのリンクをまとめました。',
         keywords='異環,アナンタ,Ananta,NTE,ローソン,LAWSON,罗森,コラボ,中国公式,Bilibili',
         tag_ja='ニュース', tag_en='News',
         h1_ja='ローソン × 異環 コラボ開催中', h1_en='LAWSON x Ananta Collaboration Now Live',
         sub_ja='ローソンと『異環』のコラボレーションが開催中です。',
         sub_en='The LAWSON x Ananta collaboration is now live.',
         m1_ja='プラットフォーム：Bilibili', m1_en='Platform: Bilibili',
         m2_ja='2026.10.12 - 2027.01.03', m2_en='2026.10.12 - 2027.01.03',
         ),
]

# NEWS 内容单独构造（因为体量较大）
NEWS_CONTENT = {
    'news-endfield-echoes.html': dict(
        ja='''      <img class="art-img" src="efmusic.jpg" alt="明日方舟：終末地 特別公演「镌宇留声」">
      <p>『<strong>明日方舟：終末地（Arknights: Endfield）</strong>』の特別公演「<strong>镌宇留声</strong>（ENDFIELD ECHOES）」が、<strong>2027年1月1日から1月3日</strong>まで<strong>上海</strong>で開催されます。</p>
      <div class="news-highlight-box">公演：明日方舟：終末地 特別公演「镌宇留声」<br>会場：上海・世博展覧館 H1館<br>日程：2027年1月1日〜1月3日（3日間・昼夜2回・全6公演）<br>チケット：Bilibiliアプリ限定</div>
      <h4>公演スケジュール</h4>
      <p>会期は3日間で、各日ともにデイ公演とナイト公演の2回、<strong>合計6公演</strong>が行われます。各公演の内容は同一です。</p>
      <h4>チケットについて</h4>
      <p>チケットは<strong>Bilibiliアプリ</strong>でのみ購入できます。購入時に使用できる身分証明書は以下のとおりです。</p>
      <ul class="feat">
        <li>中国大陸の有効な身分証</li>
        <li>外国籍のパスポート（非中国籍）</li>
        <li>台湾居民来往大陸通行証</li>
        <li>港澳居民来往内地通行証</li>
        <li>港澳台居民居住証</li>
      </ul>
      <p>第一次販売は<strong>全体の40%</strong>です。第二次販売の詳細は公式の続報で案内されます。</p>
      <h4>公式リンク</h4>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1275621113895845926?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> 公式のお知らせを見る（Bilibili）</a></p>
      <p style="margin-top:12px;"><a class="ext-btn" style="background:linear-gradient(135deg,#fb7299,#e05780);" href="https://space.bilibili.com/1265652806?spm_id_from=333.1369.opus.module_author_avatar.click" target="_blank" rel="noopener"><i class="fab fa-bilibili"></i> 終末地 公式アカウント（Bilibili）</a></p>''',
        en='''      <img class="art-img" src="efmusic.jpg" alt="Arknights: Endfield special concert">
      <p>The <strong>Arknights: Endfield</strong> special concert &ldquo;<strong>ENDFIELD ECHOES</strong>&rdquo; will be held in <strong>Shanghai</strong> from <strong>January 1 to January 3, 2027</strong>.</p>
      <div class="news-highlight-box">Concert: Arknights: Endfield Special Concert &ldquo;ENDFIELD ECHOES&rdquo;<br>Venue: Shanghai World Expo Exhibition &amp; Convention Center, Hall H1<br>Dates: January 1&ndash;3, 2027 (3 days, day and evening shows, 6 performances in total)<br>Tickets: Bilibili app only</div>
      <h4>Schedule</h4>
      <p>The event runs for three days, with a daytime and an evening performance each day &mdash; <strong>six performances in total</strong>. All performances have the same content.</p>
      <h4>Tickets</h4>
      <p>Tickets can only be purchased through the <strong>Bilibili app</strong>. The following forms of identification are accepted at purchase:</p>
      <ul class="feat">
        <li>Valid mainland China ID card</li>
        <li>Passport (non-Chinese nationals)</li>
        <li>Taiwan Residents\' Travel Permit to the Mainland</li>
        <li>Mainland Travel Permit for Hong Kong and Macao Residents</li>
        <li>Residence Permit for Hong Kong, Macao and Taiwan Residents</li>
      </ul>
      <p>The first ticket sale covers <strong>40% of total capacity</strong>. Details of the second sale will be announced by the official account.</p>
      <h4>Official links</h4>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1275621113895845926?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> View the official announcement (Bilibili)</a></p>
      <p style="margin-top:12px;"><a class="ext-btn" style="background:linear-gradient(135deg,#fb7299,#e05780);" href="https://space.bilibili.com/1265652806?spm_id_from=333.1369.opus.module_author_avatar.click" target="_blank" rel="noopener"><i class="fab fa-bilibili"></i> Endfield official account (Bilibili)</a></p>''',
    ),
    'news-wuwatappo.html': dict(
        ja='''      <img class="art-img" src="wuwatappo.jpg" alt="鳴潮 デスクトップマスコット「Wuwa Tappo」">
      <p>『<strong>鳴潮（Wuthering Waves）</strong>』のデスクトップマスコット「<strong>Wuwa Tappo</strong>」が<strong>正式に配信開始</strong>されました。ゲームに登場する<strong>全キャラクター</strong>のデスクトップ用アバターが収録されています。</p>
      <div class="news-highlight-box">ソフト：Wuwa Tappo（鳴潮 デスクトップマスコット）<br>収録：全キャラクター<br>料金：無料<br>入手：マウス・キーボード操作1,000回ごとに宝箱1個（クールダウン30分）</div>
      <h4>キャラクターの入手方法</h4>
      <p>マウスやキーボードの操作が累計<strong>1,000回</strong>に達するごとに、ランダムなキャラクターが入った<strong>宝箱</strong>を1個獲得できます。宝箱の獲得には<strong>30分</strong>のクールダウンがあります。</p>
      <p>その他の詳しい仕様については、ダウンロード後にアプリ内でご確認ください。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1263359478347071496?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> 公式のお知らせを見る（Bilibili）</a></p>
      <h4>ダウンロード</h4>
      <p>配布ページは<strong>国際版（日本向け）</strong>と<strong>中国版</strong>の2つに分かれています。お使いの環境に合わせてお選びください。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#16a085,#0f7f68);" href="https://download-wutheringwaves-wuwatappo.kurogames-global.com/download/jp/" target="_blank" rel="noopener"><i class="fas fa-download"></i> 国際版（日本向け）をダウンロード</a></p>
      <p style="margin-top:12px;"><a class="ext-btn" style="background:linear-gradient(135deg,#64748b,#475569);" href="https://download-mc-wuwatappo.kurogames-global.com/download/" target="_blank" rel="noopener"><i class="fas fa-download"></i> 中国版をダウンロード</a></p>''',
        en='''      <img class="art-img" src="wuwatappo.jpg" alt="Wuthering Waves desktop pet Wuwa Tappo">
      <p><strong>Wuwa Tappo</strong>, the desktop pet for <strong>Wuthering Waves</strong>, is now <strong>officially available</strong>. It includes desktop avatars of <strong>every character</strong> in the game.</p>
      <div class="news-highlight-box">Software: Wuwa Tappo (Wuthering Waves desktop pet)<br>Contents: All characters<br>Price: Free<br>Unlock: One chest per 1,000 mouse/keyboard inputs (30-minute cooldown)</div>
      <h4>How to unlock characters</h4>
      <p>For every cumulative <strong>1,000</strong> mouse or keyboard inputs, you receive one <strong>chest</strong> containing a random character. Obtaining a chest has a <strong>30-minute cooldown</strong>.</p>
      <p>For other specifications and details, please check inside the app after downloading.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1263359478347071496?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> View the official announcement (Bilibili)</a></p>
      <h4>Download</h4>
      <p>There are two download pages: the <strong>international (Japan) version</strong> and the <strong>China version</strong>. Please choose the one that matches your environment.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#16a085,#0f7f68);" href="https://download-wutheringwaves-wuwatappo.kurogames-global.com/download/jp/" target="_blank" rel="noopener"><i class="fas fa-download"></i> Download the international (Japan) version</a></p>
      <p style="margin-top:12px;"><a class="ext-btn" style="background:linear-gradient(135deg,#64748b,#475569);" href="https://download-mc-wuwatappo.kurogames-global.com/download/" target="_blank" rel="noopener"><i class="fas fa-download"></i> Download the China version</a></p>''',
    ),
    'news-endfield-uniqlo.html': dict(
        ja='''      <img class="art-img" src="efut.jpg" alt="明日方舟：終末地 × UNIQLO コラボ">
      <p>『<strong>明日方舟：終末地（Arknights: Endfield）</strong>』と <strong>UNIQLO（優衣庫）</strong> のコラボレーションが<strong>開催中</strong>です。期間は<strong>1年間</strong>。</p>
      <div class="news-highlight-box">コラボ：明日方舟：終末地 × UNIQLO<br>期間：1年間<br>詳細：Weibo公式アカウントにて確認可能</div>
      <p>コラボの詳細については、以下のリンクから Weibo の公式投稿をご確認ください。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#ff6600,#e65100);" href="https://weibo.com/7745672941/ReHI9aIo3" target="_blank" rel="noopener"><i class="fab fa-weibo"></i> Weibo 公式投稿を見る</a></p>
      <p style="margin-top:22px;">デザインに興味のある方は、こちらの特設サイトもご覧ください。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/toy/skland-uniqlo-2026/index.html" target="_blank" rel="noopener"><i class="fas fa-palette"></i> デザイン特設サイト（Bilibili）</a></p>
      <p class="byline">原作者（Bilibili）：<a href="https://www.bilibili.com/video/BV16uhN68EK9/" target="_blank" rel="noopener">動画を見る</a></p>''',
        en='''      <img class="art-img" src="efut.jpg" alt="Arknights: Endfield x UNIQLO collaboration">
      <p>The collaboration between <strong>Arknights: Endfield</strong> and <strong>UNIQLO</strong> is now <strong>live</strong>, running for <strong>one full year</strong>.</p>
      <div class="news-highlight-box">Collab: Arknights: Endfield x UNIQLO<br>Duration: 1 year<br>Details: Available on the official Weibo account</div>
      <p>For full details, see the official Weibo post via the link below.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#ff6600,#e65100);" href="https://weibo.com/7745672941/ReHI9aIo3" target="_blank" rel="noopener"><i class="fab fa-weibo"></i> View Official Weibo Post</a></p>
      <p style="margin-top:22px;">Interested in the designs? Check out the dedicated site as well.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/toy/skland-uniqlo-2026/index.html" target="_blank" rel="noopener"><i class="fas fa-palette"></i> Design Special Site (Bilibili)</a></p>
      <p class="byline">Original author (Bilibili): <a href="https://www.bilibili.com/video/BV16uhN68EK9/" target="_blank" rel="noopener">Watch the video</a></p>''',
    ),
    'news-wuthering-concert.html': dict(
        ja='''      <img class="art-img" src="wwlive.jpg" alt="鳴潮 ライブコンサート「新たなる世界へ」">
      <p>『<strong>鳴潮（Wuthering Waves）</strong>』のライブコンサート「<strong>致予新世界</strong>」が、<strong>Bilibili</strong> にて独占配信中です。</p>
      <div class="news-highlight-box">配信プラットフォーム：Bilibili（独占）<br>イベント：鳴潮「致予新世界」ライブコンサート<br>視聴：いつでもフル回放をご覧いただけます</div>
      <p>鳴潮の世界観を舞台にした豪華なライブコンサート。ゲーム内の楽曲をオーケストラ演奏で楽しめるほか、特別演出やサプライズも収録されています。</p>
      <p>以下のリンクからBilibiliにていつでもご視聴いただけます。Bilibiliアカウントにログインすることで、より高画質での視聴が可能です。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/video/BV1XhKr69EDd/" target="_blank" rel="noopener"><i class="fas fa-play-circle"></i> Bilibili で視聴する</a></p>''',
        en='''      <img class="art-img" src="wwlive.jpg" alt="Wuthering Waves live concert To the New World">
      <p>The <strong>Wuthering Waves</strong> live concert &ldquo;<strong>To the New World</strong>&rdquo; is now exclusively available on <strong>Bilibili</strong>.</p>
      <div class="news-highlight-box">Platform: Bilibili (Exclusive)<br>Event: Wuthering Waves &ldquo;To the New World&rdquo; Live Concert<br>Availability: Full replay available anytime</div>
      <p>A spectacular live concert set in the world of Wuthering Waves. Enjoy game soundtracks performed by a live orchestra, along with special performances and surprises.</p>
      <p>You can watch the full concert anytime via the link below. Log in to your Bilibili account for higher video quality.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/video/BV1XhKr69EDd/" target="_blank" rel="noopener"><i class="fas fa-play-circle"></i> Watch on Bilibili</a></p>''',
    ),
    'news-lawson-ananta.html': dict(
        ja='''      <img class="art-img" src="lsnet.png" alt="ローソン × 異環 コラボ">
      <p>『<strong>異環（アナンタ / Ananta）</strong>』と <strong>ローソン（LAWSON／罗森）</strong> のコラボレーションが<strong>開催中</strong>です。</p>
      <div class="news-highlight-box">コラボ：ローソン × 異環<br>期間：2026年10月12日 〜 2027年1月3日<br>詳細：公式のお知らせにて確認可能</div>
      <p>コラボ商品のラインナップや実施に関する詳しい情報は、以下のリンクから公式のお知らせをご確認ください。</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1253714306788229128?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> 公式のお知らせを見る（Bilibili）</a></p>''',
        en='''      <img class="art-img" src="lsnet.png" alt="LAWSON x Ananta collaboration">
      <p>The collaboration between <strong>Ananta</strong> (異環) and <strong>LAWSON</strong> is now <strong>live</strong>.</p>
      <div class="news-highlight-box">Collab: LAWSON x Ananta<br>Period: Oct 12, 2026 - Jan 3, 2027<br>Details: Available in the official announcement</div>
      <p>For the collaboration product lineup and further details, please see the official announcement via the link below.</p>
      <p><a class="ext-btn" style="background:linear-gradient(135deg,#00a1d6,#008ac7);" href="https://www.bilibili.com/opus/1253714306788229128?spm_id_from=333.1387.0.0" target="_blank" rel="noopener"><i class="fas fa-external-link-alt"></i> View the official announcement (Bilibili)</a></p>''',
    ),
}

# ---------- 服务介绍页数据（12サービス・bilibiliは既存ガイドへ集約） ----------
SERVICE_PAGES = [
    dict(file='site-taobao.html', c1='#ff5000', c2='#d94400', c3='#fff0e8', ogtype='article',
         title_ja='淘宝（タオバオ）とは｜中国最大のオンラインショッピング | CtW.web',
         desc_ja='淘宝（Taobao）はアリババグループが運営する中国最大級のECサイト。特徴・日本からの使い方・注意点をまとめました。',
         keywords='淘宝,タオバオ,Taobao,中国,通販,アリババ,ネットショッピング,中国版',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='淘宝（タオバオ）', h1_en='Taobao',
         sub_ja='中国最大級のオンラインショッピング。膨大な出品数と価格帯の広さが特徴です。',
         sub_en="China's largest online shopping platform, with an enormous range of products and prices.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://www.taobao.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='淘宝（タオバオ）は、アリババグループが運営する中国最大級のオンラインショッピングサイトです。個人商店から大手メーカーまで膨大な出品者が集まり、日用品・衣類・家電・コスメまで、ほぼ何でも揃います。',
         intro_en='Taobao is China\u2019s largest online shopping platform, operated by Alibaba Group. It hosts an enormous range of sellers, from individual shops to major manufacturers, covering almost everything from daily goods to apparel, electronics and cosmetics.',
         feat_ja=['出品数が桁違い：中国最大のC2Cモール', '価格帯が非常に広い：安価な日用品から高級品まで', '工場直販の出品も多く、メーカーと直接やり取りできる場合がある', 'ライブコマース（ライブ配信での販売）が活発'],
         feat_en=['Massive selection: China\u2019s largest C2C marketplace', 'A very wide price range, from cheap daily goods to premium items', 'Many factory-direct sellers; you can sometimes contact makers directly', 'Live-commerce (selling via live streams) is very active'],
         use_ja='閲覧は誰でもできますが、購入には中国国内の決済手段が必要になる場合が多く、日本から購入するには転送サービスや代行サービスを経由するのが一般的です。日本語には基本的に対応していません。',
         use_en='Browsing is open to anyone, but buying usually requires a Chinese payment method. From Japan, people typically go through a forwarding or proxy service. The site is basically Chinese-only.',
         tip_ja='中国のゲーム公式グッズやコラボ商品も、淘宝・天猫で発売されることが多くあります。',
         tip_en='Official Chinese game merchandise and collaboration goods are often released on Taobao and Tmall.',
         related=[('site-jd.html','京東（JD.com）','JD.com'),('site-xianyu.html','閑魚（Xianyu）','Xianyu'),('site-pdd.html','拼多多（Pinduoduo）','Pinduoduo')]),

    dict(file='site-jd.html', c1='#e1251b', c2='#b81c14', c3='#fdeceb', ogtype='article',
         title_ja='京東（JD.com）とは｜自社物流が強い中国のECサイト | CtW.web',
         desc_ja='京東（JD.com）は自社物流網を持つ中国の大手B2Cオンラインショッピングサイト。配送の速さと正規品の扱いが特徴です。',
         keywords='京東,JD,JD.com,ジンドン,中国,通販,B2C,正規品,中国版',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='京東（JD.com）', h1_en='JD.com',
         sub_ja='自社物流網を持つ中国の大手B2Cオンラインショッピングサイトです。',
         sub_en="A major Chinese B2C e-commerce site with its own logistics network.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://www.jd.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='京東（JD.com、ジンドン）は、中国の大手B2Cオンラインショッピングサイトです。自社物流網を持ち、配送の速さと正規品の取り扱いで知られています。',
         intro_en='JD.com is a major Chinese B2C e-commerce platform. It is known for its own logistics network, fast delivery, and handling of genuine products.',
         feat_ja=['自社物流：当日〜翌日配送が一般的', '家電・3C製品に強い', '返品・保証の仕組みが比較的整っている', 'ゲーム公式グッズなどコラボ商品の販売チャネルにもなる'],
         feat_en=['Own logistics: same-day to next-day delivery is common', 'Strong in home appliances and 3C products', 'Relatively well-developed returns and warranty', 'Also a sales channel for collaboration goods such as official game merchandise'],
         use_ja='日本語には基本的に対応していません。購入には中国国内の決済手段が必要になる場合が多く、日本からは転送・代行サービスを使うのが一般的です。',
         use_en='Basically Chinese-only. Buying usually requires a Chinese payment method; from Japan, forwarding or proxy services are the usual route.',
         tip_ja='「速く届く」「正規品が安心」という点で、中国国内では淘宝と並んで使われます。',
         tip_en='It is used alongside Taobao in China for its speed and reliability on genuine goods.',
         related=[('site-taobao.html','淘宝（タオバオ）','Taobao'),('site-pdd.html','拼多多（Pinduoduo）','Pinduoduo')]),

    dict(file='site-xianyu.html', c1='#ffb400', c2='#d49400', c3='#fff6e3', ogtype='article',
         title_ja='閑魚（Xianyu）とは｜中国のフリマ・中古取引アプリ | CtW.web',
         desc_ja='閑魚（Xianyu）はアリババ系の中国版フリマサービス。メルカリに近い位置づけで、中国のレア物・限定品が見つかることもあります。',
         keywords='閑魚,シエンユー,Xianyu,中国,フリマ,中古,メルカリ,アリババ',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='閑魚（Xianyu）', h1_en='Xianyu',
         sub_ja='アリババ系の中国版フリマサービス。個人間取引が中心です。',
         sub_en="Alibaba's second-hand marketplace, centred on person-to-person trading.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://2.taobao.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='閑魚（シエンユー）は、アリババグループ（淘宝系）が運営する中古・フリマ取引プラットフォームです。日本のメルカリに近い位置づけで、個人間（C2C）の取引が中心です。',
         intro_en='Xianyu is a second-hand marketplace run by Alibaba Group (the Taobao family). It is similar in role to Japan\u2019s Mercari, centred on person-to-person (C2C) trading.',
         feat_ja=['個人間取引（C2C）が中心', '中古品・コレクターズアイテムが豊富', '中国の限定品やレア物が見つかることもある', '価格交渉（値引き）が当たり前'],
         feat_en=['Centred on C2C trading', 'Rich in used goods and collector items', 'You can sometimes find China-limited or rare items', 'Price negotiation (haggling) is normal'],
         use_ja='やり取りは中国語が基本のため、翻訳ツールが必要です。日本からの取引は、転送・代行サービスを経由するのが現実的です。',
         use_en='Communication is in Chinese, so a translation tool is needed. From Japan, going through a forwarding or proxy service is the practical route.',
         tip_ja='話しかけずに購入する「一方的な取引」に向いています。やり取りが少ないぶん、言葉の壁も小さくなります。',
         tip_en='It suits one-way purchases where you buy without chatting, which also lowers the language barrier.',
         related=[('site-taobao.html','淘宝（タオバオ）','Taobao'),('site-jd.html','京東（JD.com）','JD.com')]),

    dict(file='site-pdd.html', c1='#e02e24', c2='#b5241c', c3='#fdecea', ogtype='article',
         title_ja='拼多多（Pinduoduo）とは｜共同購入で安い中国のEC | CtW.web',
         desc_ja='拼多多（Pinduoduo）はグループ購入を特徴とする中国のECプラットフォーム。世界的な Temu の本家にあたります。',
         keywords='拼多多,Pinduoduo,ピンドゥオドゥオ,中国,通販,Temu,共同購入,格安',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='拼多多（Pinduoduo）', h1_en='Pinduoduo',
         sub_ja='グループ購入（共同購入）を特徴とする中国のECプラットフォームです。',
         sub_en="A Chinese e-commerce platform built around group buying.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://www.pinduoduo.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='拼多多（ピンドゥオドゥオ、PDD）は、グループ購入（共同購入）を特徴とする中国のECプラットフォームです。世界展開する Temu の本家にあたります。',
         intro_en='Pinduoduo (PDD) is a Chinese e-commerce platform built around group buying. It is the Chinese origin of the globally expanding Temu.',
         feat_ja=['グループ購入で低価格を実現', '日用品・食品が強い', '地方や中価格帯のユーザーに浸透', 'Temu の原型となったモデル'],
         feat_en=['Group buying enables low prices', 'Strong in daily goods and food', 'Widely used in regional and mid-price segments', 'The model that became Temu'],
         use_ja='日本語には基本的に対応していません。日本から使う場合は、同源の Temu のほうが取り組みやすいことが多いです。',
         use_en='Basically Chinese-only. From Japan, the related service Temu is often easier to use.',
         tip_ja='「とにかく安く探す」用途に向いています。',
         tip_en='Best suited to finding the lowest possible prices.',
         related=[('site-taobao.html','淘宝（タオバオ）','Taobao'),('site-jd.html','京東（JD.com）','JD.com')]),

    dict(file='site-weibo.html', c1='#e6162d', c2='#b81124', c3='#fdebed', ogtype='article',
         title_ja='微博（Weibo）とは｜中国版Twitterの使い方と特徴 | CtW.web',
         desc_ja='微博（Weibo）は中国版Twitterとも呼ばれるマイクロブログ。速報性と公式アカウントの集積が特徴です。',
         keywords='微博,Weibo,ウェイボー,中国版Twitter,SNS,中国,公式アカウント',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='微博（ウェイボー）', h1_en='Weibo',
         sub_ja='中国版Twitterとも呼ばれるマイクロブログ。速報性が高く、公式アカウントが集まります。',
         sub_en="China's microblogging service — often called the Chinese Twitter.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://weibo.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='微博（ウェイボー）は、中国版Twitterとも呼ばれるマイクロブログサービスです。企業・芸能人・メディア・個人が情報を発信し、速報やトレンドの拡散力が高いのが特徴です。',
         intro_en='Weibo is a microblogging service often described as China\u2019s Twitter. Companies, celebrities, media and individuals post here, and it is known for spreading breaking news and trends quickly.',
         feat_ja=['速報性が高い：ニュースやトレンドが素早く広がる', '公式アカウントが集まる：企業・ゲーム・芸能の一次情報源', '「熱捜」で話題がランキング化される', '画像・動画・長文の投稿も可能'],
         feat_en=['Highly immediate: news and trends spread fast', 'Home to official accounts — a primary source for companies, games and celebrities', '"Hot search" ranks trending topics', 'Supports images, video and long-form posts'],
         use_ja='閲覧は比較的しやすいですが、投稿や連絡には中国の携帯番号での登録が必要な場合が多く、日本語には基本対応していません。',
         use_en='Browsing is relatively easy, but posting or contacting usually requires registering with a Chinese phone number. Basically Chinese-only.',
         tip_ja='中国のゲーム公式や企業の最新発表は、Weibo が一次情報になることが多くあります。',
         tip_en='For Chinese game studios and companies, Weibo is often the primary source for announcements.',
         related=[('site-xiaohongshu.html','小紅書（RED）','Xiaohongshu (RED)'),('site-douyin.html','抖音（Douyin）','Douyin')]),

    dict(file='site-xiaohongshu.html', c1='#ff2442', c2='#d41c36', c3='#ffe9ed', ogtype='article',
         title_ja='小紅書（RED）とは｜中国のライフスタイル共有アプリ | CtW.web',
         desc_ja='小紅書（Xiaohongshu / RED）は旅行・グルメ・コスメの情報が豊富な中国のライフスタイル共有プラットフォームです。',
         keywords='小紅書,シャオホンシュー,RED,Xiaohongshu,中国,旅行,SNS,ライフスタイル',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='小紅書（シャオホンシュー / RED）', h1_en='Xiaohongshu (RED)',
         sub_ja='旅行・グルメ・コスメの情報が豊富な、中国のライフスタイル共有プラットフォームです。',
         sub_en="China's lifestyle-sharing platform, rich in travel, food and beauty content.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://www.xiaohongshu.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='小紅書（シャオホンシュー、RED）は、ライフスタイル情報を共有する中国のプラットフォームです。Instagram と Pinterest を合わせたような性格で、特に旅行・グルメ・コスメ・ファッションの情報が豊富です。',
         intro_en='Xiaohongshu (RED) is a Chinese lifestyle-sharing platform — something like Instagram combined with Pinterest. It is especially rich in travel, food, beauty and fashion content.',
         feat_ja=['個人の体験談ベース：実際に訪れた人の投稿が中心', '旅行情報が強い：中国国内の観光情報が充実', '商品レビューが多く、購買判断に直結', '非公式の生の声が読める'],
         feat_en=['Based on personal experience posts', 'Strong travel content, including detailed domestic guides', 'Plenty of product reviews that feed purchase decisions', 'Offers informal, first-hand voices'],
         use_ja='閲覧だけなら比較的取り組みやすいですが、登録・投稿には中国の携帯番号が必要な場合が多いです。',
         use_en='Browsing is relatively accessible, but registering and posting often require a Chinese phone number.',
         tip_ja='中国旅行の計画前に見ると、日本語では出てこない現地情報が得られます。',
         tip_en='Before planning a trip to China, it offers local information you will not find in Japanese.',
         related=[('site-weibo.html','微博（Weibo）','Weibo'),('site-douyin.html','抖音（Douyin）','Douyin')]),

    dict(file='site-douyin.html', c1='#2b2b3a', c2='#14141d', c3='#eeeef2', ogtype='article',
         title_ja='抖音（Douyin）とは｜TikTokの中国版ショート動画 | CtW.web',
         desc_ja='抖音（Douyin）は字節跳動（ByteDance）が運営する中国のショート動画プラットフォーム。TikTok と同源ですが中国国内向けです。',
         keywords='抖音,Douyin,ドウイン,中国版TikTok,TikTok,中国,ショート動画,ByteDance',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='抖音（ドウイン）', h1_en='Douyin',
         sub_ja='中国のショート動画プラットフォーム。TikTok と同源ですが、中国国内向けに運営されています。',
         sub_en='The Chinese short-video platform — same origin as TikTok, but run for the China market.',
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://www.douyin.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='抖音（ドウイン）は、字節跳動（ByteDance）が運営する中国のショート動画プラットフォームです。海外版の TikTok と同源ですが、中国国内向けに独立して運営されています。',
         intro_en='Douyin is the Chinese short-video platform run by ByteDance. It shares its origin with TikTok but is operated independently for the China market.',
         feat_ja=['ショート動画が中心：音楽・ダンス・生活ネタなど', 'ライブコマースが活発：動画から直接購入できる', '幅広い年齢層に浸透：都市部から地方まで', '中国国内の流行の発信源'],
         feat_en=['Short videos at the core: music, dance, everyday life', 'Active live-commerce — you can buy directly from videos', 'Reaches a broad age range, urban and regional', 'A source of domestic trends in China'],
         use_ja='中国国内向けのサービスで、海外からの利用には制限があります。日本では TikTok のほうが一般的です。',
         use_en='It targets the China market and has restrictions for overseas users. In Japan, TikTok is the more common option.',
         tip_ja='中国の最新トレンドや、日本ではまだ知られていない商品を知るのに向いています。',
         tip_en='Useful for spotting the latest Chinese trends and products not yet known in Japan.',
         related=[('site-weibo.html','微博（Weibo）','Weibo'),('site-xiaohongshu.html','小紅書（RED）','Xiaohongshu (RED)')]),

    dict(file='site-qqmusic.html', c1='#31c27c', c2='#249a5f', c3='#e8f9f0', ogtype='article',
         title_ja='QQ音楽とは｜テンセントの音楽ストリーミング | CtW.web',
         desc_ja='QQ音楽はテンセント（Tencent）が運営する中国の主要な音楽ストリーミングサービス。豊富な楽曲ライセンスが特徴です。',
         keywords='QQ音楽,QQミュージック,Tencent,テンセント,中国,音楽,ストリーミング',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='QQ音楽', h1_en='QQ Music',
         sub_ja='テンセントが運営する中国の主要な音楽ストリーミングサービスです。',
         sub_en="A major Chinese music streaming service run by Tencent.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://y.qq.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='QQ音楽は、テンセント（Tencent）が運営する中国の主要な音楽ストリーミングサービスです。豊富な楽曲ライセンスを保有し、中国で広く使われています。',
         intro_en='QQ Music is a major Chinese music streaming service operated by Tencent. It holds extensive music licensing and is widely used in China.',
         feat_ja=['楽曲ライセンスが豊富', '中国のポップスやゲーム音楽が充実', '歌詞表示など再生機能が揃っている', 'テンセントのサービス群と連携'],
         feat_en=['Extensive music licensing', 'Strong in Chinese pop and game music', 'Well-equipped playback features such as lyrics display', 'Integrated with Tencent\u2019s service ecosystem'],
         use_ja='再生にはアカウントでのログインが必要な場合が多く、中国国内向けのサービスです。日本語には基本対応していません。',
         use_en='Playback often requires logging in, and the service targets the China market. Basically Chinese-only.',
         tip_ja='中国のゲーム楽曲や、日本では配信されていないアーティストを探すのに向いています。',
         tip_en='Good for finding Chinese game soundtracks and artists not distributed in Japan.',
         related=[('site-neteasemusic.html','網易云音楽','NetEase Cloud Music'),('bilibili-guide.html','Bilibiliの使い方','How to use Bilibili')]),

    dict(file='site-neteasemusic.html', c1='#c20c0c', c2='#9a0a0a', c3='#fbeaea', ogtype='article',
         title_ja='網易云音楽（NetEase Cloud Music）｜中国の音楽アプリ | CtW.web',
         desc_ja='網易云音楽は網易（NetEase）が運営する中国の音楽ストリーミング。コメント文化とプレイリストが特徴です。',
         keywords='網易云音楽,NetEase,ネトイーズ,中国,音楽,ストリーミング,コメント',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='網易云音楽（NetEase Cloud Music）', h1_en='NetEase Cloud Music',
         sub_ja='網易が運営する中国の音楽ストリーミング。コメント文化が独特です。',
         sub_en="NetEase's music streaming service, known for its distinctive comment culture.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://music.163.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='網易云音楽（NetEase Cloud Music）は、網易（NetEase）が運営する中国の音楽ストリーミングサービスです。楽曲に加え、ユーザーのコメントやプレイリスト文化が特徴です。',
         intro_en='NetEase Cloud Music is a Chinese music streaming service run by NetEase. Beyond the music itself, it is known for its user comments and playlist culture.',
         feat_ja=['コメント文化が独特：曲ごとに感想が集まる', 'プレイリストとレコメンドが強い', '中国語楽曲やインディーズに強い', 'コミュニティ色が濃い'],
         feat_en=['A distinctive comment culture — each song collects listener reactions', 'Strong playlists and recommendations', 'Good coverage of Chinese-language and indie music', 'A strong community feel'],
         use_ja='再生にはアカウントでのログインが必要な場合が多く、中国国内向けのサービスです。',
         use_en='Playback often requires logging in, and the service targets the China market.',
         tip_ja='中国のインディーズやゲーム楽曲の発掘に向いています。',
         tip_en='Well suited to discovering Chinese indie music and game soundtracks.',
         related=[('site-qqmusic.html','QQ音楽','QQ Music'),('bilibili-guide.html','Bilibiliの使い方','How to use Bilibili')]),

    dict(file='site-amap.html', c1='#00a0e9', c2='#007fb8', c3='#e6f5fd', ogtype='article',
         title_ja='高徳地図（Amap）とは｜中国の地図・ナビサービス | CtW.web',
         desc_ja='高徳地図（Amap）はアリババ系の中国の地図・ナビゲーションサービス。リアルタイム交通情報が強みです。',
         keywords='高徳地図,アマップ,Amap,中国,地図,ナビ,アリババ,交通情報',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='高徳地図（Amap）', h1_en='Amap (Gaode Maps)',
         sub_ja='アリババ系の中国の地図・ナビゲーションサービス。リアルタイム交通情報が強みです。',
         sub_en="Alibaba's Chinese map and navigation service, strong on real-time traffic.",
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://amap.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='高徳地図（Amap）は、アリババグループが提供する中国の地図・ナビゲーションサービスです。リアルタイムの交通情報と、生活サービスとの連携が強みです。',
         intro_en='Amap is a Chinese map and navigation service provided by Alibaba Group. It stands out for real-time traffic information and integration with everyday services.',
         feat_ja=['リアルタイム交通情報が強力', '車・バス・徒歩のルート検索に対応', '周辺の店舗・飲食店情報が充実', 'アリババのサービス群と連携'],
         feat_en=['Powerful real-time traffic information', 'Routing for driving, bus and walking', 'Rich information on nearby shops and restaurants', 'Integrated with Alibaba services'],
         use_ja='中国国内向けのサービスで、中国語が基本です。中国を訪れる際に、現地で使うのが一般的です。',
         use_en='It targets the China market and is basically in Chinese. It is typically used on the ground when visiting China.',
         tip_ja='中国では Google マップが実用的に使いにくいため、現地では高徳地図などが使われます。',
         tip_en='Google Maps is not practically usable in China, so services like Amap are used locally.',
         related=[('site-baidumap.html','百度地図','Baidu Map'),('site-xiaohongshu.html','小紅書（RED）','Xiaohongshu (RED)')]),

    dict(file='site-baidumap.html', c1='#2932e1', c2='#1f27b3', c3='#eaeafd', ogtype='article',
         title_ja='百度地図（Baidu Map）とは｜百度の地図サービス | CtW.web',
         desc_ja='百度地図（Baidu Map）は検索エンジンで知られる百度が提供する中国の地図・ナビゲーションサービスです。',
         keywords='百度地図,バイドゥ,Baidu Map,中国,地図,ナビ,検索',
         tag_ja='サービス紹介', tag_en='Service',
         h1_ja='百度地図（Baidu Map）', h1_en='Baidu Maps',
         sub_ja='検索エンジンで知られる百度が提供する中国の地図・ナビゲーションサービスです。',
         sub_en='A Chinese map and navigation service from Baidu, the search engine company.',
         m1_ja='更新日：2026年9月16日', m1_en='Updated: September 16, 2026',
         site='https://map.baidu.com/', site_ja='公式サイト', site_en='Official Site',
         intro_ja='百度地図（Baidu Map）は、検索エンジンで知られる百度（Baidu）が提供する地図・ナビゲーションサービスです。検索エンジンとの連携が特徴です。',
         intro_en='Baidu Maps is a map and navigation service from Baidu, the company behind China\u2019s leading search engine. Its integration with search is a defining feature.',
         feat_ja=['百度検索との連携が強い', '中国国内の地図データが充実', '公共交通・徒歩ルートに対応', '周辺情報の検索がしやすい'],
         feat_en=['Tight integration with Baidu search', 'Comprehensive map data for China', 'Supports public transport and walking routes', 'Easy search for nearby information'],
         use_ja='中国国内向けで中国語が基本です。日本からは閲覧中心の利用になります。',
         use_en='Targets the China market and is basically in Chinese. From Japan it is mainly used for browsing.',
         tip_ja='高徳地図と並ぶ、中国の主要な地図サービスです。',
         tip_en='Along with Amap, one of China\u2019s two major map services.',
         related=[('site-amap.html','高徳地図（Amap）','Amap (Gaode Maps)'),('site-weibo.html','微博（Weibo）','Weibo')]),
]


def service_content(s):
    def block(lang):
        out = [f'      <p class="lead">{s["intro_" + lang]}</p>']
        out.append('      <h4>' + ('主な特徴' if lang == 'ja' else 'Key features') + '</h4>')
        out.append('      <ul class="feat">')
        for x in s['feat_' + lang]:
            out.append(f'        <li>{x}</li>')
        out.append('      </ul>')
        out.append('      <h4>' + ('日本から使うには' if lang == 'ja' else 'Using it from Japan') + '</h4>')
        out.append(f'      <p>{s["use_" + lang]}</p>')
        out.append(f'      <p class="note-box">{s["tip_" + lang]}</p>')
        rel = s.get('related') or []
        if rel:
            out.append('      <h4>' + ('関連ページ' if lang == 'ja' else 'Related pages') + '</h4>')
            li = ' ・ '.join(
                f'<a href="{f}">{(ja if lang == "ja" else en)}</a>' for (f, ja, en) in rel)
            out.append(f'      <p>{li}</p>')
        return '\n'.join(out)
    return block('ja'), block('en')


RELATED = {
    # ゲームページ → 関連ニュース
    'game-kuro.html': [
        ('news-wuwatappo.html',
         '鳴潮 デスクトップマスコット「Wuwa Tappo」配信開始',
         'Wuthering Waves Desktop Pet Wuwa Tappo Now Available'),
        ('news-wuthering-concert.html',
         '鳴潮「新世界へ」ライブコンサート 独占配信中',
         'Wuthering Waves Concert Now Exclusive on Bilibili'),
    ],
    'game-hypergryph.html': [
        ('news-endfield-echoes.html',
         '明日方舟：終末地 特別公演「镌宇留声」開催',
         'Arknights: Endfield Special Concert ENDFIELD ECHOES'),
        ('news-endfield-uniqlo.html',
         '明日方舟：終末地 × UNIQLO コラボ開催中',
         'Arknights: Endfield x UNIQLO Collaboration Now Live'),
    ],
    'game-ananta.html': [
        ('news-lawson-ananta.html',
         'ローソン × 異環 コラボ開催中',
         'LAWSON x Ananta Collaboration Now Live'),
    ],
    # ニュースページ → 関連ゲームページ
    'news-wuthering-concert.html': [
        ('game-kuro.html',
         'KURO GAMES（庫洛）中国公式ガイド',
         'KURO GAMES — Official China Guide'),
    ],
    'news-endfield-uniqlo.html': [
        ('game-hypergryph.html',
         'Hypergryph（鷹角網絡）中国公式ガイド',
         'Hypergryph — Official China Guide'),
    ],
    'news-endfield-echoes.html': [
        ('game-hypergryph.html',
         'Hypergryph（鷹角網絡）中国公式ガイド',
         'Hypergryph — Official China Guide'),
    ],
    'news-lawson-ananta.html': [
        ('game-ananta.html',
         '異環（Ananta / NTE）中国公式ガイド',
         'Ananta (NTE) — Official China Guide'),
    ],
    'news-wuwatappo.html': [
        ('game-kuro.html',
         'KURO GAMES（庫洛）中国公式ガイド',
         'KURO GAMES — Official China Guide'),
    ],
}


def rel_html(items, lang):
    """関連リンクブロックを生成。items が無ければ空文字。"""
    if not items:
        return ''
    head = '関連ページ' if lang == 'ja' else 'Related pages'
    out = ['      <div class="rel-box">',
           '        <h4>%s</h4>' % head,
           '        <ul>']
    for href, ja, en in items:
        label = ja if lang == 'ja' else en
        out.append('          <li><span class="rel-ar">&#8594;</span><a href="%s">%s</a></li>'
                   % (href, label))
    out.append('        </ul>')
    out.append('      </div>')
    return '\n'.join(out)


def faq_html(items, lang):
    """FAQ ブロック。items が無ければ空文字。"""
    if not items:
        return ''
    head = 'よくある質問' if lang == 'ja' else 'FAQ'
    out = ['      <h4>%s</h4>' % head]
    for q, a in items:
        out.append('      <div class="faq-item">')
        out.append('        <p class="faq-q">Q. %s</p>' % q)
        out.append('        <p class="faq-a">A. %s</p>' % a)
        out.append('      </div>')
    return '\n'.join(out)


def build(p, content_ja, content_en, has_m2=False):
    if p.get('faq_ja'):
        content_ja = content_ja + '\n' + faq_html(p['faq_ja'], 'ja')
    if p.get('faq_en'):
        content_en = content_en + '\n' + faq_html(p['faq_en'], 'en')
    meta_html = f'      <span><i class="fas fa-info-circle"></i> <span data-i18n="m1">{p["m1_ja"]}</span></span>'
    if has_m2:
        meta_html += f'\n      <span><i class="fas fa-calendar-alt"></i> <span data-i18n="m2">{p["m2_ja"]}</span></span>'
    if p.get('site'):
        meta_html += f'\n      <span><i class="fas fa-globe"></i> <a href="{p["site"]}" target="_blank" rel="noopener" data-i18n="m3">{p["site_ja"]}</a></span>'
    if p.get('updated'):
        upd = p['updated']
        meta_html += (f'\n      <span><i class="fas fa-sync-alt"></i> '
                      f'<span data-i18n="m4">最終更新：{upd[:4]}年{int(upd[5:7])}月{int(upd[8:10])}日</span></span>')

    i18n = {
        'ja': {'doc_title': p['title_ja'], 'back': 'ホームに戻る', 'tag': p['tag_ja'],
               'h1': p['h1_ja'], 'sub': p['sub_ja'], 'm1': p['m1_ja'],
               'cta_h': 'サイトについて', 'cta_p': '運営者・サイトの目的・お問い合わせ先は、サイト紹介ページでご案内しています。',
               'cta_about': 'サイト紹介を見る', 'cta_home': 'ホームに戻る'},
        'en': {'doc_title': p['title_ja'], 'back': 'Back to home', 'tag': p['tag_en'],
               'h1': p['h1_en'], 'sub': p['sub_en'], 'm1': p['m1_en'],
               'cta_h': 'About this site', 'cta_p': 'Learn about the operator, the purpose of this site, and how to get in touch.',
               'cta_about': 'View site introduction', 'cta_home': 'Back to home'},
    }
    if has_m2:
        i18n['ja']['m2'] = p['m2_ja']; i18n['en']['m2'] = p['m2_en']
    if p.get('site'):
        i18n['ja']['m3'] = p['site_ja']; i18n['en']['m3'] = p['site_en']
    if p.get('updated'):
        upd = p['updated']
        i18n['ja']['m4'] = f'最終更新：{upd[:4]}年{int(upd[5:7])}月{int(upd[8:10])}日'
        i18n['en']['m4'] = 'Updated: %s %d, %s' % (
            ['January', 'February', 'March', 'April', 'May', 'June', 'July',
             'August', 'September', 'October', 'November', 'December'][int(upd[5:7]) - 1],
            int(upd[8:10]), upd[:4])

    article = {
        "@type": "Article",
        "headline": p['h1_ja'], "description": p['desc_ja'],
        "image": "https://webctwguid.com/" + p.get('ogimage', 'header.jpg'),
        "author": {"@type": "Organization", "name": "CtW.web"},
        "publisher": {"@type": "Organization", "name": "CtW.web"},
        "datePublished": p.get('date', '2026-09-15'),
        "dateModified": p.get('updated', p.get('date', '2026-09-15')),
        "inLanguage": "ja",
        "mainEntityOfPage": "https://webctwguid.com/" + p['file']
    }
    if p.get('faq_ja'):
        faqpage = {
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}}
                           for q, a in p['faq_ja']]
        }
        jsonld = json.dumps({"@context": "https://schema.org", "@graph": [article, faqpage]},
                            ensure_ascii=False)
    else:
        article = dict(article); article = {"@context": "https://schema.org", **article}
        jsonld = json.dumps(article, ensure_ascii=False)

    rel_ja = rel_html(RELATED.get(p['file']), 'ja')
    rel_en = rel_html(RELATED.get(p['file']), 'en')

    html = TEMPLATE
    for k, v in [
        ('{{TITLE_JA}}', p['title_ja']), ('{{DESC_JA}}', p['desc_ja']), ('{{KEYWORDS}}', p['keywords']),
        ('{{C1}}', p['c1']), ('{{C2}}', p['c2']), ('{{C3}}', p['c3']),
        ('{{FILE}}', p['file']), ('{{OGTYPE}}', p['ogtype']), ('{{JSONLD}}', jsonld),
        ('{{OGIMAGE}}', 'https://webctwguid.com/' + p.get('ogimage', 'header.jpg')),
        ('{{TAG_JA}}', p['tag_ja']), ('{{H1_JA}}', p['h1_ja']), ('{{SUB_JA}}', p['sub_ja']),
        ('{{META_HTML}}', meta_html),
        ('{{CONTENT_JA}}', content_ja), ('{{CONTENT_EN}}', content_en),
        ('{{CTA_H_JA}}', i18n['ja']['cta_h']), ('{{CTA_P_JA}}', i18n['ja']['cta_p']),
        ('{{I18N_JSON}}', json.dumps(i18n, ensure_ascii=False, indent=2)),
        ('{{RELATED_JA}}', rel_ja), ('{{RELATED_EN}}', rel_en),
    ]:
        html = html.replace(k, v)
    return html


def main():
    n = 0
    # 游戏页
    for p in GAME_PAGES:
        ja, en = game_content(p['key'], p['intro_ja'], p['intro_en'])
        html = build(p, ja, en, has_m2=False)
        with open(os.path.join(OUT_DIR, p['file']), 'w', encoding='utf-8') as f:
            f.write(html)
        n += 1
        print('生成', p['file'])
    # 新闻页
    for p in NEWS_PAGES:
        c = NEWS_CONTENT[p['file']]
        html = build(p, c['ja'], c['en'], has_m2=True)
        with open(os.path.join(OUT_DIR, p['file']), 'w', encoding='utf-8') as f:
            f.write(html)
        n += 1
        print('生成', p['file'])
    # 服务介绍页
    for p in SERVICE_PAGES:
        ja, en = service_content(p)
        html = build(p, ja, en, has_m2=False)
        with open(os.path.join(OUT_DIR, p['file']), 'w', encoding='utf-8') as f:
            f.write(html)
        n += 1
        print('生成', p['file'])
    print('合计', n, '页')


if __name__ == '__main__':
    main()
