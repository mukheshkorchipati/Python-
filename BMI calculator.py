def bmi_calculator():
    print("BMI Calculator")
    name = input("Enter your name: ")
    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in cm: "))
        height_m = height / 100
        bmi = weight / (height_m ** 2)
        print(f"\n{name}, your BMI is: {bmi:.2f}")
        if bmi < 18.5:
            print("You are Underweight")
        elif bmi < 25:
            print("You are Normal weight")
        elif bmi < 30:
            print("You are Overweight")
        else:
            print("You are Obese")
    except:
        print("Invalid input, please enter numbers only.")

while True:
    bmi_calculator()
    again = input("\nDo you want to calculate again? (y/n): ").lower()
    if again != 'y':
        print("Thank you for using BMI Calculator.")
        break