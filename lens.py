"""Offline cohort comparison. Reports contain no input labels or free text."""
import argparse, csv, json
from collections import defaultdict
from datetime import datetime, timezone
from itertools import groupby
from pathlib import Path
from statistics import median

def count(row, key):
    value = str(row.get(key, '')).strip()
    if not value.isascii() or not value.isdecimal() or len(value)>15:
        raise ValueError(key)
    return int(value)

def analyze(posts):
    seen, batches, history = set(), [], defaultdict(list)
    for i, r in enumerate(posts,1):
        try:
            platform, author, kind, ident = (str(r[k] if r.get(k) is not None else '').strip() for k in
                ('platform','author','content_type','id'))
            if not author or not ident or (platform,author,ident) in seen:
                raise ValueError
            t = datetime.fromisoformat(str(r['created_at']).replace('Z','+00:00'))
            if t.utcoffset() is None:
                raise ValueError
            age = count(r,'age_hours') if r.get('age_hours') not in ('',None) else None
            views = count(r,'views')
            saves = count(r,'bookmarks') if r.get('bookmarks') not in ('',None) else None
            if saves is not None and saves>views:
                raise ValueError
            seen.add((platform,author,ident))
            batches.append((t.astimezone(timezone.utc),i,(platform,author,kind,age),views,saves))
        except (KeyError,ValueError,TypeError,AttributeError,OverflowError):
            raise ValueError(f'第 {i} 条记录缺字段、重复或数值/时间无效') from None
    if not batches:
        raise ValueError('输入为空')
    result=[]
    for _,batch in groupby(sorted(batches),key=lambda b:b[0]):
        pending=[]
        for _,i,k,v,s in batch:
            h=history[k][-20:]
            base=median(h) if h else 0
            ratio=v/base if base else None
            rate=1000*s/v if v and s is not None else None
            label='历史不足' if len(h)<5 else '基线为零' if not base else '常规'
            if len(h)>=5 and base:
                mad=median(abs(n-base) for n in h)
                if ratio>=3 and v>=base+3*mad:
                    label='待复核' if v<500 or k[-1] is None else '异常增长'
            result.append(dict(row=i,views=v,prior=len(h),baseline=base if h else None,
                multiple=round(ratio,2) if ratio is not None else None,
                saves_per_1k=round(rate,2) if rate is not None else None,
                age_known=k[-1] is not None,status=label))
            pending.append((k,v))
        for k,v in pending:
            history[k].append(v)
    return result

def export(rows,out):
    out.mkdir(parents=True,exist_ok=False)
    (out/'metrics.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
    leaders=sorted((r for r in rows if r["status"]=="异常增长"),key=lambda r:r["multiple"],reverse=True)[:5]
    if leaders:
        scenes=[dict(title=f"记录 {r['row']} · 收藏率",caption=f"播放 {r['views']} 次，是历史中位数的 {r['multiple']} 倍",percent=round(100*r["saves_per_1k"]/1000,3),seconds=4) for r in leaders if r["saves_per_1k"] is not None]
        if scenes:
            (out/"story.json").write_text(json.dumps(dict(scenes=scenes),ensure_ascii=False,indent=2),encoding="utf8")
    html="""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<style>body{margin:6% auto;width:92%;max-width:960px;background:#f4f6fa;color:#132640;font:16px system-ui}
table{width:100%;background:white;border-collapse:collapse}td,th{padding:13px;text-align:left;border-bottom:1px solid #ddd}
b{color:#067766}meter{width:68px}div{overflow:auto}</style>
<small>VIRAL LENS　/　离线分析</small><h1>哪些视频值得再看？</h1>
<p>按历史倍数排序。行号对应原始记录，缺失值显示为 —。历史不足 5 条时不判定异常。</p>
<div><table><tr><th>行号<th>播放<th>历史数<th>中位数<th>倍数<th>千播收藏<th>观察时长<th>判断</tr>"""
    for r in sorted(rows,key=lambda r:r['multiple'] or 0,reverse=True):
        html+='<tr>'+''.join('<td>'+str(r[k] if r[k] is not None else '—') for k in
            ('row','views','prior','baseline','multiple'))
        html+=f""" <meter min="0" max="6" value="{r['multiple'] or 0}"></meter>
<td>{r['saves_per_1k'] if r['saves_per_1k'] is not None else '—'}<td>{'同小时' if r['age_known'] else '未知'}
<td><b>{r['status']}</b></tr>"""
    (out/'index.html').write_text(html+'</table></div><p>未知观察时长或播放不足 500 的高倍记录需复核。收藏缺失不计为零。倍数仅供选题参考。</p>',encoding='utf8')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    p.add_argument('out',type=Path)
    a=p.parse_args()
    with a.source.open(encoding='utf-8-sig',newline='') as f:
        if a.source.suffix.lower()=='.csv':
            reader=csv.DictReader(f)
            csv_header=reader.fieldnames or []
            data=list(reader)
        else:
            data=json.load(f)
    if a.source.suffix.lower()=='.csv' and len(csv_header)!=len(set(csv_header)):
        raise ValueError('重复的 CSV 列名')
    export(analyze(data['posts'] if isinstance(data,dict) else data),a.out)

