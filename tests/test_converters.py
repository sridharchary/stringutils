import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import stringutils as su
def test_camel_to_snake():
    assert su.camel_to_snake("Camel Case") == "camel_case"

def test_snake_to_camel():
    assert su.snake_to_camel("snake_case") == "snakecase"

def test_slugify():
    assert su.slugify("Hello World") == "hello-world"

def test_is_palindrom():
    assert su.is_palindrom("racecar")
    