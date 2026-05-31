print("Hello")

name=input ("What'your name?")

weight=float(input("weight"))

height=float(input("height"))

BMI= weight/height**2

if BMI <18.5:
    print("underweight")

if BMI>=18.5 and BMI <25:
    print("normal")

if BMI > 25 :
    print("overweight")

print(BMI)