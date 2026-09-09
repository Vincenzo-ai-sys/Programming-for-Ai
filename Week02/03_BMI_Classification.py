weight = float(input("Enter your weight in Kilogams :"))
height = float (input("Enter your Height in Meters :"))

BMI=(weight/height)**2

if(BMI<18.5):
    status = "Under weight"
elif(BMI<25):
    status = "Normal"
elif(BMI<30):
    status = "Overweight"
else :
    status = "Obese haha Fatso "

print(status)             
