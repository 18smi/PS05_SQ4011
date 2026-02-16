from plates import is_valid

def test_correct():
    assert is_valid("hello"), "Failed: hello"
    assert not is_valid("E4444"), "Failed: E4444"
    assert not is_valid("j    j"), "Failed: j    j"
    assert not is_valid("TR34EH"), "Failed: TR34EH"
    assert not is_valid("#ARAR7"), "Failed: #ARAR7"