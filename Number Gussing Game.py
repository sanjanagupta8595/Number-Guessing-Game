topic = "NUMBER GUSSING GAME"
print(topic.center(50))


secret_num = 14
print("YOU HAVE ONLY 5 ATTEMPS!!")
for i in range(5):
    n = int (input("Enter your number : "))
    if n == secret_num:
     print("winner")
     break

    elif n>secret_num:
        print("value is lower")
    else:
       print("value is upper")
else :
    print("TRY AGAIN")