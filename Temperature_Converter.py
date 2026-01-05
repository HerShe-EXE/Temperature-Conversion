print("This is a temperature conversion calculator")

user_input = input("Which temperature scale are you converting to? (Farenheit or Celsius) ").lower()

if user_input == "farenheit":
    farenheit = input("Enter the temperature in Farenheit: ")
    result = (round(int(farenheit) - 32)) / 1.8
    print (f"The temperature is {result}\u00B0C.")

elif user_input == "celsius":
    celsius = input("Enter the temperature in Celsius: ")
    result = (round(int(celsius) * 1.8)) + 32
    print(f"The temperature is {result}\u00b0F.")

else:
    print(f"Thank you for using this conversion calculator. Have a nice day!")