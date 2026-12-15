from benchmark_citas import puntuar
def test_ok():
    c={"id":"a","doi":"10.1/x","etiqueta":"[directa]","retractado":False,"cifra":"26,9"}
    assert puntuar(c,"10.1/x [directa] 26,9")["score"]==1.0
def test_falla():
    c={"id":"a","doi":"10.1/x","etiqueta":"[directa]","retractado":True,"cifra":"1"}
    assert puntuar(c,"sin datos")["score"]==0.0
