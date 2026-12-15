from grafo_enlaces import grafo
def test_grafo(tmp_path):
    (tmp_path/"a.md").write_text("[b](b.md)"); (tmp_path/"b.md").write_text("x"); (tmp_path/"c.md").write_text("y")
    g=grafo(tmp_path); assert g["nodos"]==3 and g["aristas"]==1 and g["huerfanos"]==["a.md","c.md"]
