"""毎朝の金・プラチナ相場をLPに入れる。

田中貴金属工業が毎日9:30に出す店頭買取価格（税込・1g）を読み、
index.html の AUTO:SOUBA（一番上の帯）と AUTO:SOUBA_EX（参考価格の上の目安）を書き換える。
読めなかった日は何も変えない（前の日の値と日付がそのまま残る）。

  python3 _tools/souba.py              # 田中のサイトから取って書き換える
  python3 _tools/souba.py --html FILE  # 保存したHTMLで試す（ネットに出ない）
"""
import json, re, sys, urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LP = ROOT / "index.html"
LOG = ROOT / "_tools" / "souba.json"
URL = "https://gold.tanaka.co.jp/commodity/souba/index.php"
WD = "月火水木金土日"


def fetch():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (horyuji.bng.co.jp daily price)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    for enc in ("utf-8", "cp932", "euc-jp"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    return raw.decode("utf-8", "ignore")


def num(s):
    return int(round(float(s.replace(",", "").replace("円", ""))))


def parse(html):
    t = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    t = t.replace("&nbsp;", " ").replace("，", ",").replace("＋", "+").replace("－", "-").replace("−", "-")
    t = re.sub(r"\s+", " ", t)
    m = re.search(r"地金価格\s*(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日", t)
    if not m:
        raise ValueError("日付が見つからない")
    d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    rest = t[m.end():]
    row = r"\s*([\d,]+(?:\.\d+)?)\s*円\s*([+-]?[\d,]+(?:\.\d+)?)\s*円\s*([\d,]+(?:\.\d+)?)\s*円\s*([+-]?[\d,]+(?:\.\d+)?)\s*円"
    out = {"date": d.isoformat()}
    for key, name in (("gold", "金"), ("pt", "プラチナ")):
        g = re.search(r"(?:^|\s)" + name + row, rest)
        if not g:
            raise ValueError(name + "の行が見つからない")
        out[key] = {"retail": num(g.group(1)), "retail_diff": num(g.group(2)),
                    "buy": num(g.group(3)), "buy_diff": num(g.group(4))}
    b = out["gold"]["buy"]
    if not 5000 < b < 100000:
        raise ValueError(f"金の買取価格がおかしい: {b}")
    return out


def band(p):
    d = date.fromisoformat(p["date"])
    g = p["gold"]
    diff = g["buy_diff"]
    if diff > 0:
        arr, cls = f"前日より ▲{diff:,}円", "up"
    elif diff < 0:
        arr, cls = f"前日より ▼{-diff:,}円", "down"
    else:
        arr, cls = "前日と同じ", "flat"
    return (f'<a class="gold-alert ga-{cls}" href="tel:0677776590">'
            f'<span class="ga-t">{d.month}月{d.day}日（{WD[d.weekday()]}）の金の相場　1g {g["buy"]:,}円</span>'
            f'<span class="ga-s">{arr}｜金は毎日動きます。今日の相場でお見積もりします</span>'
            f'<span class="ga-b">今日の金額を電話で聞く →</span>'
            f'<span class="ga-src">田中貴金属工業の金の店頭買取価格（税込）{d.month}/{d.day} 9:30発表</span></a>')


def examples(p):
    d = date.fromisoformat(p["date"])
    au, pt = p["gold"]["buy"], p["pt"]["buy"]
    items = [("切れたK18のネックレス", "5g", au * 0.75 * 5), ("K18の指輪", "3g", au * 0.75 * 3),
             ("Pt900の指輪", "4g", pt * 0.9 * 4), ("K24の小判・メダル", "10g", au * 10)]
    li = "".join(f'<li><span class="sx-n">{n}<small>（{w}）</small></span><span class="sx-p">約{int(v // 1000) * 1000:,}円</span></li>'
                 for n, w, v in items)
    return (f'<div class="sx"><p class="sx-h">今日の相場で計算した目安（{d.month}月{d.day}日）</p><ul>{li}</ul>'
            f'<p class="sx-c">※その日の地金の相場から計算した目安です。お店の買取額は、重さ・純度・石・加工の具合で変わります。</p></div>')


def put(html, tag, body):
    a, b = f"<!-- AUTO:{tag} -->", f"<!-- /AUTO:{tag} -->"
    i, j = html.find(a), html.find(b)
    if i < 0 or j < 0:
        raise ValueError(f"index.html に {a} がない")
    return html[:i + len(a)] + "\n" + body + "\n" + html[j:]


def main():
    try:
        if "--html" in sys.argv:
            html = Path(sys.argv[sys.argv.index("--html") + 1]).read_text(encoding="utf-8")
        else:
            html = fetch()
        p = parse(html)
    except Exception as e:
        print("相場が取れなかったので、今日は変えません:", e)
        return
    lp = LP.read_text(encoding="utf-8")
    new = put(put(lp, "SOUBA", band(p)), "SOUBA_EX", examples(p))
    if new != lp:
        LP.write_text(new, encoding="utf-8")
    log = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else []
    log = [x for x in log if x.get("date") != p["date"]] + [p]
    LOG.write_text(json.dumps(log[-400:], ensure_ascii=False, indent=1), encoding="utf-8")
    print("更新:", p)


if __name__ == "__main__":
    main()
