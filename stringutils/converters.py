import re
import unicodedata

def camel_to_snake(name: str) -> str:
    name=name.replace(' ','')
    return re.sub(r'(?<!^)(?=[A-Z])', '_', name).lower()

def snake_to_camel(name: str) -> str:
    parts= name.split('_')
    return parts[0]+ ''.join(word for word in parts[1:])

def slugify(text: str)-> str:
    text=unicodedata.normalize('NFKD',text).encode('ascii','ignore').decode('utf-8')
    text =re.sub(r'[^a-zA-Z0-9]+','-',text)
    print(text.strip('-').lower())
    return text.strip('-').lower()
   