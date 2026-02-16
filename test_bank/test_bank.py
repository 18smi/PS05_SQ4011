from bank import value

def test_correct():
    assert value("hello") == 0, "Failed: hello"
    assert value("hi") == 20, "Failed: hi"
    assert value("afternoon") == 100, "Failed: afternoon"
    assert value("          hello") == 0, "Failed:         hello"
    assert value("696##';") == 100, "Failed: 696##';"