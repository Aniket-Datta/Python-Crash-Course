# object -> dictionary -> JSON text, and then all the way back
import json
from dataclasses import dataclass, asdict


@dataclass
class Settings:
    theme: str
    font_size: int


settings = Settings("dark", 14)

text = json.dumps(asdict(settings))
print("JSON text:", text)          # {"theme": "dark", "font_size": 14}

loaded = Settings(**json.loads(text))
print("Loaded:   ", loaded)
print("Same data:", loaded == settings)   # True
