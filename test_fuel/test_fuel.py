from fuel import convert


def test_convert():
    assert convert("8/12") == 8/12, "Failed: 8/12"
    assert convert("200/1932") == 200/1932, "Failed: 200/1932"
    assert convert("5/9999") == 5/9999, "Failed: 5/9999"
    assert convert("words"), "Failed: words"
    assert convert("3*5"), "Failed: 2*5"
