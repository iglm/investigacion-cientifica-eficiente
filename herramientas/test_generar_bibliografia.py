from generar_bibliografia import fmt
R={"author":[{"family":"Andrieu","given":"A"}],"title":"T","container-title":"J","DOI":"10.1/x","issued":{"date-parts":[[2024]]}}
def test_estilos():
    for e in ["apa","vancouver","chicago","mla","ieee","bibtex"]:
        assert "10.1/x" in fmt(R,e)
