weight = int(input("What is your weight in kg? "))
height = float(input("What is your height in meters? "))

bmi = round(weight / (height ** 2))

if bmi > 25:
     print("overweight")
elif bmi < 18.5:
     print("underweight")
else:
     print("normal weight")

print(bmi)

