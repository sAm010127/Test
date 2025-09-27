#Refrences
import passl.createpassword as gene
while True:
    user_password_lenght = int(input("ENTER YOUR PASSWORD LENGHT: "))
    my_password = gene.generate_password(user_password_lenght)
    print(my_password)
    reply = input("do you want more?(y/n)\n")
    if reply.lower() == 'y':
        continue
    elif reply.lower() == "n":
        break
    else:
        print("Can't understand!")
        break


