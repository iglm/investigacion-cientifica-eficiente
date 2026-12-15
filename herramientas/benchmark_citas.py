#!/usr/bin/env python3
"""Benchmark de citas: puntúa respuestas contra preguntas doradas (sin red)."""
import json, sys
def puntuar(caso, resp):
    checks={"doi": caso["doi"] in resp, "etiqueta": caso["etiqueta"] in resp,
            "retractacion": ("retract" in resp.lower()) == caso["retractado"],
            "cifra": str(caso["cifra"]) in resp}
    return {"id":caso["id"],"checks":checks,"score":sum(checks.values())/len(checks)}
def main():
    casos=json.load(open(sys.argv[1])); resps=json.load(open(sys.argv[2]))
    out=[puntuar(c,resps.get(c["id"],"")) for c in casos]
    print(json.dumps({"casos":out,"promedio":sum(o["score"] for o in out)/max(len(out),1)},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
