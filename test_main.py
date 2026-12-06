from main import make_qrcode, is_valid_url


def test_is_valid_url():
    assert is_valid_url("https://google.com")


# זה לא https
def test_is_not_valid_url():
    assert not is_valid_url("http://google.com")


def test_empty_after_https():
    assert not is_valid_url("https://")


def test_make_qrcode_creates_file(tmp_path):
    path = tmp_path / "qrcode.png"
    make_qrcode("https://google.com", str(path))
    assert path.exists()
