print("Hello, Welcome to the Dictionary Game!")
print("Let's create a dictionary with your information!")

key1 = input("\nWhat's your name? ")
value1 = input("What' your age? ")
key2 = input("What's your favorite color? ")
value2 = input("What's your favorite food? ")
key3 = input("What's your favorite sport? ")
value3 = input("What's your favourite movie? ")

my_dict = {
    key1: value1,
    key2: value2,   
    key3: value3
}

print(f"\nHere is your dictionary:{my_dict} ")
yes_no = input("\nDo you want to change any value? (yes/no) ")

if yes_no.lower() == "yes":
    old_value = input("What value do you want to change? ")
    if old_value not in my_dict.values():
        print("The value you entered does not exist in the dictionary! Sorry!")
    else:
        for char in my_dict:
            if my_dict[char] == old_value:
               new_value = input("What is the new value? ")
               my_dict[char] = new_value
               print(f"\nHere is your updated dictionary-: {my_dict}")
               break