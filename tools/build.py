# 猿(src.png=本番saru2の透過正本)の幅を枠の何%にするかだけ振る。背景#F7F5F3・絵は不変
from PIL import Image
import os
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D)
V=[("0",75.5,"現行","いま本番のアイコン。実測で猿の幅が枠の約75%"),
   ("1",84,"少し大きく","余白を半分に。耳あての赤い波も枠内に収まる"),
   ("2",92,"大きく","余白は四辺ともごく薄い。ホーム画面で猿の顔がはっきり見える"),
   ("3",100,"枠いっぱい","猿の幅が枠と同じ。角丸の内側にぎりぎり収まる"),
   ("4",108,"少しはみ出す","両端の耳・赤い波が枠の外に少し出て切れる。顔は大きい"),
   ("5",116,"はみ出す","耳と波がはっきり切れる。顔が最大。切れ方が許せるかが分かれ目")]
src=Image.open(f"{D}/src.png").convert("RGBA"); src=src.crop(src.getbbox())
S=1024
for n,pct,*_ in V:
    k=S*pct/100/src.width; lo=src.resize((round(src.width*k),round(src.height*k)),Image.LANCZOS)
    bg=Image.new("RGBA",(S,S),"#F7F5F3"); bg.alpha_composite(lo,((S-lo.width)//2,(S-lo.height)//2)) if lo.width<=S and lo.height<=S else bg.paste(lo,((S-lo.width)//2,(S-lo.height)//2),lo)
    bg=bg.convert("RGB"); bg.resize((180,180),Image.LANCZOS).save(f"{R}/icons/{n}.png"); bg.resize((512,512),Image.LANCZOS).save(f"{R}/icons/{n}-512.png")
apps=lambda c:"".join(f'<div class="app"><i style="background:{x}"></i><b>App</b></div>' for x in c)
def card(n,pct,t,d):
    no="現行" if n=="0" else n
    def ph(bg):
        a=apps(["#5AC8FA","#34C759","#FF9500"]); b=apps(["#AF52DE","#FF3B30","#007AFF"])
        return f'<figure><div class="ph" style="background:{bg}"><div class="grid">{a}<div class="app"><img src="icons/{n}.png"><b>よみきき</b></div>{b}</div></div><figcaption>ホーム画面の実寸</figcaption></figure>'
    return f'''<section class="card"><header><span class="no">{no}</span><h2>{t}</h2><code>猿の幅 {pct:g}%</code></header><p>{d}</p>
<div class="row">{ph("linear-gradient(160deg,#cfe3f2,#f4e9da)")}{ph("linear-gradient(160deg,#2a2d3a,#0e0f14)")}
<figure class="big"><img src="icons/{n}-512.png" alt="{no}"><figcaption>拡大表示</figcaption></figure></div></section>'''
html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>よみきき アイコンの猿サイズ5案</title><link rel="icon" href="icons/3.png">
<meta property="og:title" content="よみきき アイコンの猿サイズ5案"><meta property="og:image" content="https://yukitchy.github.io/mina-yomikiki-iconsize-01/icons/3-512.png">
<style>
*{{box-sizing:border-box;margin:0}}body{{font-family:"Hiragino Sans","Noto Sans JP",sans-serif;background:#F7F5F3;color:#161616;padding:48px 24px 80px}}
.wrap{{max-width:1120px;margin:0 auto}}h1{{font-size:24px;font-weight:700}}.lead{{margin:8px 0 40px;color:#555;font-size:14px;line-height:1.8}}
.card{{background:#fff;border-radius:12px;padding:24px;margin-bottom:24px}}
header{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}}.no{{font-size:28px;font-weight:700;color:#B02117;min-width:28px}}h2{{font-size:18px}}
code{{font:13px ui-monospace,Menlo,monospace;background:#F2F0ED;padding:2px 8px;border-radius:4px}}
.card>p{{margin:6px 0 20px 40px;font-size:13px;color:#555}}
.row{{display:flex;gap:16px;flex-wrap:wrap;margin-left:40px;align-items:flex-start}}figure{{text-align:center}}figcaption{{font-size:11px;color:#777;margin-top:6px}}
.ph{{width:240px;height:200px;border-radius:20px;padding:22px 16px}}
.grid{{display:grid;grid-template-columns:repeat(4,1fr);row-gap:16px}}
.app{{display:flex;flex-direction:column;align-items:center;gap:4px}}
.app i,.app img{{width:46px;height:46px;border-radius:22.37%;display:block;opacity:.85}}.app img{{opacity:1}}
.app b{{font-size:8px;font-weight:500;color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.4);white-space:nowrap}}
.big img{{width:200px;height:200px;border-radius:22.37%;box-shadow:0 1px 3px rgba(0,0,0,.15)}}
@media(max-width:640px){{h1{{font-size:19px}}body{{padding:32px 16px 64px}}.card{{padding:20px 16px}}.card>p,.row{{margin-left:0}}.row{{justify-content:center}}}}
</style></head><body><div class="wrap"><h1>よみきき アイコンの猿サイズ5案</h1>
<p class="lead">猿の絵と背景色は変えず、アイコン内での大きさだけを段階的に振りました。左2枚は明るい壁紙・暗い壁紙に置いた実寸（スマホ画面での見え方）、右は拡大です。番号で選んでください（本番にはまだ反映していません）。</p>
{"".join(card(*v) for v in V)}</div></body></html>'''
open(f"{R}/index.html","w").write(html)
