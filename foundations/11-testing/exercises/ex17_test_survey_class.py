# Test a class that stores survey responses
class AnonymousSurvey:
    def __init__(self, question):
        self.question = question
        self.responses = []

    def store_response(self, response):
        self.responses.append(response)


def test_store_single_response():
    survey = AnonymousSurvey("What language did you first learn?")
    survey.store_response("Python")
    assert "Python" in survey.responses


def test_store_three_responses():
    survey = AnonymousSurvey("What language did you first learn?")
    for response in ["Python", "C", "JavaScript"]:
        survey.store_response(response)
    assert len(survey.responses) == 3
    assert survey.responses == ["Python", "C", "JavaScript"]


if __name__ == "__main__":
    test_store_single_response()
    test_store_three_responses()
    print("2 tests passed")
