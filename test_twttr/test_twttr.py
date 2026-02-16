from twttr import shorten

def test_correct():
    assert shorten("twitter") == "twttr", "Failed: twitter"
    assert shorten("AbCdEfGhI") == "bCdfGh", "Failed: AbCdEfGhI"
    assert shorten("245tre451") == "245tr451", "Failed: 245tre451"
    assert shorten("xed#']/.:*yup") == "xd#']/.:*yp", "Failed: xed#']/.:*yup"
    assert shorten("quick\0\n") == "qck\0\n", "Failed: quick\0\n"
   
    