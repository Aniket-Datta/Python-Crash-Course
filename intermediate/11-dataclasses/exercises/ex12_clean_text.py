# Tidy up messy text as soon as the object is created
from dataclasses import dataclass


@dataclass
class Person:
    name: str

    def __post_init__(self):
        self.name = self.name.strip().title()


for text in ["  asha rao ", "RAVI KUMAR", "meera"]:
    print(Person(text))
