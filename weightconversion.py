weight = float(input("Enter your weight:"))
unit = input("Enter the unit(kg or lbs):").lower()

if unit == "kg":
    weight = weight * 2.205
    unit = "lbs"
    print(f"Your weight is {round(weight,2)} {unit}")
elif unit == "lbs":
    weight =  weight / 2.205
    unit = "kgs"
    print(f"Your weight is  {round(weight,2)} {unit}")
else:
    print(f"The unit {unit} is not valid")
