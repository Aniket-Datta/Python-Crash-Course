# A classmethod can manage a shared class attribute
class Robot:
    count = 0

    def __init__(self):
        Robot.count += 1

    @classmethod
    def reset(cls):
        cls.count = 0


Robot()
Robot()
print(Robot.count)   # 2
Robot.reset()
print(Robot.count)   # 0
