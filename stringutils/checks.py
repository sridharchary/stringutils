def is_palindrom(s: str) -> str:
    s = ''.join(c for c in s if c.isalnum())
    return s==s[::-1]