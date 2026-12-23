# A staticmethod is a plain helper grouped under the class
class Email:
    @staticmethod
    def is_valid(address):
        return "@" in address


print(Email.is_valid("a@b.com"))   # True
print(Email.is_valid("nope"))      # False
