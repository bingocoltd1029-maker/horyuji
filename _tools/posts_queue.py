# 予約記事に日付をつける（build.py が今日までの分だけ公開する）
# ・12/8までは11/27から1日1本で出した（日付はそのまま）
# ・12/9からは1日4本（りょうさんの依頼 12/8）。残りの予約記事と「おうちのお宝さがし」（queue5_*.py）を交互に並べる
# ・年末年始の記事は12/22に出す
import datetime, importlib
from queue1 import Q as Q1
from queue2 import Q as Q2
from queue3 import Q as Q3
from queue4 import Q as Q4
_all=Q1+Q2+Q3+Q4
_n=[q for q in _all if q['slug']=='nenmatsu-nenshi'][0]; _all.remove(_n); _all.insert(25,_n)

START=datetime.date(2026,11,27)
FAST=datetime.date(2026,12,9)   # ここから1日4本
PER_DAY=4

_old=[]
for i,q in enumerate(_all):
    d=START+datetime.timedelta(days=i)
    if d<FAST or q['slug']=='nenmatsu-nenshi':
        q=dict(q); q['date']=d.isoformat() if d<FAST else '2026-12-22'; _old.append(q)
_rest=[q for q in _all if q['slug'] not in {p['slug'] for p in _old}]

_q5=[]
for k in range(1,9):
    try:
        _q5+=importlib.import_module(f'queue5_{k}').Q
    except ModuleNotFoundError:
        pass

# 残りの予約記事とお宝さがしを交互に
_mix=[]
for i in range(max(len(_rest),len(_q5))):
    if i<len(_q5): _mix.append(_q5[i])
    if i<len(_rest): _mix.append(_rest[i])

POSTS=list(_old)
for i,q in enumerate(_mix):
    q=dict(q); q['date']=(FAST+datetime.timedelta(days=i//PER_DAY)).isoformat(); POSTS.append(q)
