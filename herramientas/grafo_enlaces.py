#!/usr/bin/env python3
"""Grafo de enlaces Markdown: nodos, aristas y huérfanos (sin red)."""
import pathlib, re, json, sys
def grafo(raiz):
    raiz=pathlib.Path(raiz); files={str(p.relative_to(raiz)):p for p in raiz.rglob("*.md")}
    edges={k:[] for k in files}; inbound={k:0 for k in files}
    for k,p in files.items():
        for target in re.findall(r"\]\(([^)#]+\.md)\)", p.read_text(errors="ignore")):
            t=str((p.parent/target).resolve().relative_to(raiz.resolve())) if (p.parent/target).exists() else target
            if t in files: edges[k].append(t); inbound[t]+=1
    return {"nodos":len(files),"aristas":sum(len(v) for v in edges.values()),
            "huerfanos":[k for k,v in inbound.items() if v==0 and "README" not in k]}
if __name__=="__main__": print(json.dumps(grafo(sys.argv[1]),ensure_ascii=False,indent=2))
