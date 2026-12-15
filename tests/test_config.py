from config_loader import load_config

def test_load():
    assert load_config("port: 8080") == {"port": 8080}
