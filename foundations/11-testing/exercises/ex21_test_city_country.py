# Test a function with and without its optional argument
def city_country(city, country, population=None):
    result = f"{city.title()}, {country.title()}"
    if population:
        result += f" - pop {population}"
    return result


def test_city_country_basic():
    assert city_country("santiago", "chile") == "Santiago, Chile"


def test_city_country_with_population():
    assert city_country("tokyo", "japan", 37000000) == "Tokyo, Japan - pop 37000000"


if __name__ == "__main__":
    test_city_country_basic()
    test_city_country_with_population()
    print("2 tests passed")
