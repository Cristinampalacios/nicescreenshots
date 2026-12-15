#!/usr/bin/env python3
"""Search the screenshot catalog. Usage: find_shots.py <keyword...> [--kind hero|section|site-image|cognigy-ui|fullpage] [--category 03] [--limit 20]"""
import json,sys,os,argparse
ap=argparse.ArgumentParser();ap.add_argument('words',nargs='*');ap.add_argument('--kind');ap.add_argument('--category');ap.add_argument('--limit',type=int,default=25)
a=ap.parse_args();root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows=json.load(open(root+'/catalog.json'));n=0
for r in rows:
    hay=(r['path']+' '+r['caption']+' '+r['source']).lower()
    if a.kind and r['kind']!=a.kind:continue
    if a.category and not r['category'].startswith(a.category):continue
    if all(w.lower() in hay for w in a.words):
        print(f"{r['kind']:11} {r['width']}x{r['height']:<5} {r['path']}  {r['caption'][:80]}");n+=1
        if n>=a.limit:break
print(n,'shown')
