from supabase import AuthRetryableError

from .main import hello_world

def test_hello_world():
    assert hello_world() == "hello world"
