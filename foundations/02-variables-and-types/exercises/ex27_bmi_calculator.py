# BMI = weight / height squared; round(value, 1) keeps 1 decimal place
weight_kg = 68
height_m = 1.72
bmi = weight_kg / (height_m ** 2)

print(f"Weight: {weight_kg} kg")
print(f"Height: {height_m} m")
print(f"BMI: {round(bmi, 1)}")
