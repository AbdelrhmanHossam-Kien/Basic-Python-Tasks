import random
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lowercase = "abcdefghijklmnopqrstuvwxyz"
digits = "0123456789"
symbols = "!@#$%^&*?_"
all_characters = uppercase + lowercase + digits + symbols
enough="no"
choice=int(input('''choose one of the two options:
    1.Password Generator
    2.Enter your own password'''))
if choice == 1:
    length=int(input("enter the length of the generated password"))
    while enough == "no":
        password=""
        for i in range(length):
            password+=random.choice(all_characters)
        print(f"password: {password}""\n")
        enough=input("do you want this password?(yes/no)")
    print("\n"f"Your password now is:{password}")
else:
    strength=""
    password=input("Enter your password")
    while(strength != "Very Strong password"):
        suggestions=[]
        failed_rules=0
        if len(password) < 8:
            failed_rules+=1
            suggestions.append("the password should be at least 8 characters")
        if any(char.isupper() for char in password) == False:
            failed_rules+=1
            suggestions.append("the password should contain at least one uppercase character")
        if any(char.islower() for char in password) == False:
            failed_rules+=1
            suggestions.append("the password should contain at least one lowercase character")
        if any(char in digits for char in password) == False:
            failed_rules+=1
            suggestions.append(f"password should have digits like:{digits}")
        if any(char in symbols for char in password) == False:
            failed_rules+=1
            suggestions.append(f"password should have symbols like:{symbols}")
        if failed_rules >= 3:
            strength="Weak password"
            print("Weak password")
            for i in suggestions:
                print(i)
            password=input("Enter your password again")
        elif failed_rules == 2:
            strength="Medium password"
            print("Medium password")
            for i in suggestions:
                print(i)
            password=input("Enter your password again")
        elif failed_rules == 1:
            strength="Strong password"
            print("Strong password")
            for i in suggestions:
                print(i)
            password=input("Enter your password again")
        else:
            print("Very Strong password")
            strength="Very Strong password"
    
