# One object can hold another object (composition)
class Privileges:
    def __init__(self, privileges):
        self.privileges = privileges

    def show_privileges(self):
        print("Admin can:")
        for privilege in self.privileges:
            print(f"- {privilege}")


class Admin:
    def __init__(self, name):
        self.name = name
        self.privileges = Privileges(["ban users", "delete posts", "add admins"])


admin = Admin("Asha")
print("Admin:", admin.name)
admin.privileges.show_privileges()
