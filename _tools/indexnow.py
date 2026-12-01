# IndexNow（Bing・Yandexなど）に更新したページを知らせる。GitHub Actionsから実行
# 使い方: python3 _tools/indexnow.py        → 今日更新したページだけ
#         python3 _tools/indexnow.py all    → サイトマップの全ページ
import sys,re,json,datetime,urllib.request,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY='69e7ebf8da954125a2616246d801c30b'; HOST='horyuji.bng.co.jp'
sm=open(f'{ROOT}/sitemap.xml',encoding='utf-8').read()
pairs=re.findall(r'<loc>([^<]+)</loc>\s*<lastmod>([^<]+)</lastmod>',sm)
today=(datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=9)).date().isoformat()
urls=[u for u,d in pairs] if 'all' in sys.argv else [u for u,d in pairs if d==today]
for u in (f'https://{HOST}/',f'https://{HOST}/blog/'):
    if u not in urls: urls.append(u)
body=json.dumps({'host':HOST,'key':KEY,'keyLocation':f'https://{HOST}/{KEY}.txt','urlList':urls}).encode()
req=urllib.request.Request('https://api.indexnow.org/indexnow',data=body,headers={'Content-Type':'application/json; charset=utf-8'})
try:
    r=urllib.request.urlopen(req,timeout=30); print('IndexNow',r.status,len(urls),'urls')
except Exception as e: print('IndexNow error',e)
