from hello import hello


def test_hello_value():
    assert hello() == "hello"


def test_hello_return_type():
    assert isinstance(hello(), str)


def test_hello_deterministic():
    assert hello() == hello()
