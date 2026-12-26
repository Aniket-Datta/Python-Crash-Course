# @dataclass writes __init__ and a readable print for you
from dataclasses import dataclass


@dataclass
class Movie:
    title: str
    year: int


movie = Movie("Lagaan", 2001)
print(movie)         # Movie(title='Lagaan', year=2001)
print(movie.title)   # Lagaan
