# A flag attribute (checked_out) decides what each method is allowed to do
class Book:
    def __init__(self, title):
        self.title = title
        self.checked_out = False

    def check_out(self):
        if self.checked_out:
            print(f"'{self.title}' is already checked out.")
        else:
            self.checked_out = True
            print(f"You checked out '{self.title}'.")

    def return_book(self):
        if self.checked_out:
            self.checked_out = False
            print(f"You returned '{self.title}'.")
        else:
            print(f"'{self.title}' wasn't checked out.")


book = Book("Python Crash Course")
book.check_out()
book.check_out()    # already out
book.return_book()
book.return_book()  # wasn't out
