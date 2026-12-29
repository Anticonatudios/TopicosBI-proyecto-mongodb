
# tests/test_dependencies.py

def test_pymongo_installed():
    import pymongo
    assert pymongo is not None


def test_dotenv_installed():
    import dotenv
    assert dotenv is not None


def test_pandas_installed():
    import pandas
    assert pandas is not None


def test_jupyter_installed():
    import jupyter
    assert jupyter is not None
