#!/usr/bin/env python3
"""Genera bibliografía APA/Vancouver/Chicago/MLA/IEEE/BibTeX desde CSL JSON (una ficha verificada)."""
import json, sys
def autores(r, sep=", ", etal=False):
    a=[f"{x.get('family','')}, {x.get('given','')[:1]}." if x.get('given') else x.get('family','') for x in r.get("author",[])]
    return sep.join(a[:1]+["et al."]) if etal and len(a)>1 else sep.join(a)
def anio(r): return str(r.get("issued",{}).get("date-parts",[[ "s. f."]])[0][0])
def fmt(r, estilo):
    A,T,J,D=autores(r),r.get("title",""),r.get("container-title",""),r.get("DOI","")
    if estilo=="vancouver": return f"{autores(r,'; ',True)} {T}. {J}. {anio(r)}. doi:{D}"
    if estilo=="ieee": return f"{autores(r)} \u201c{T},\u201d {J}, {anio(r)}, doi: {D}."
    if estilo=="mla": return f"{autores(r)} \u201c{T}.\u201d {J}, {anio(r)}, https://doi.org/{D}."
    if estilo=="chicago": return f"{autores(r)} \u201c{T}.\u201d {J} ({anio(r)}). https://doi.org/{D}."
    if estilo=="bibtex":
        k=(r.get("author",[{"family":"anon"}])[0].get("family","anon")+anio(r)).lower()
        return f"@article{{{k}, author={{{' and '.join(x.get('family','') for x in r.get('author',[]))}}}, title={{{T}}}, journal={{{J}}}, year={{{anio(r)}}}, doi={{{D}}}}}"
    return f"{A} ({anio(r)}). {T}. {J}. https://doi.org/{D}"  # apa
def main():
    estilo=sys.argv[1]; datos=json.load(open(sys.argv[2]))
    for r in datos: print(fmt(r,estilo))
if __name__=="__main__": main()
