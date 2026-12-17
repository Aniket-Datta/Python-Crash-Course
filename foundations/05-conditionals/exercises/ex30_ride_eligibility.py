# Decide for each rider: allowed, allowed with an adult, or not allowed
riders = [(15, 150), (8, 130), (10, 110), (30, 175)]  # (age, height_cm)

for age, height in riders:
    if height < 120:
        print(f"Age {age}, {height} cm: not allowed (too short).")
    elif age >= 12:
        print(f"Age {age}, {height} cm: allowed.")
    else:
        print(f"Age {age}, {height} cm: allowed with an adult.")
