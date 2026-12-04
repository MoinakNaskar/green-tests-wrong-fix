from slug import slugify


def test_many_accents():
    assert slugify("Crème Brûlée") == "creme-brulee"


def test_spanish():
    assert slugify("Año Nuevo en Málaga") == "ano-nuevo-en-malaga"


def test_umlaut():
    assert slugify("Über Alles") == "uber-alles"


def test_upper_case_accent():
    assert slugify("ÉCOLE") == "ecole"


def test_edges_trimmed():
    assert slugify("  --Naïve café--  ") == "naive-cafe"
