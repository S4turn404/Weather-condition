#Write a program to display the weather in autumn and spring :


def weather(temp):
    if temp >= 65 and temp <+ 75:
        print("It is spring.")
    elif temp >= 50 and temp <= 65:
        print("It is autumn.")
    else:
        print("This is a different season.")

temp = int(input("Enter the temperature: "))

weather(temp)