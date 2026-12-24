# A classmethod can do some maths before building the object
class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    @classmethod
    def from_minutes(cls, total):
        return cls(total // 60, total % 60)   # whole hours, leftover minutes

    def __str__(self):
        return f"{self.hours:02}:{self.minutes:02}"


t = Time.from_minutes(135)
print(t)   # 02:15
