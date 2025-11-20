# math game
import random

x = random.randint(1,10)
y = random.randint(1,10)

while True:
    print("1.main")
    print("2.Quit")
    cois = int(input("= "))
    if cois == 1:
        print("-- Level--")
        print("1.easy")  
        print("2.Medium")
        print("3.Hard")
        print("4.Extreme")
        play = int(input("= "))
        if play == 1:
            print("Level Easy")
            print(x, "+" ,y)
            ans = int(input("= "))
            if ans == x+y:
                print("the answer is",x+y)
                print("yes u got it")
                break
            else:
                print("try again!")

        elif play == 2:
            print("Level Medium")
            print(x, "-", y)
            ans = int(input("= "))
            if ans == x * y:
                print("The answer is", x - y)
                print("Yes! You got it!")
                break
            else:
                print("Try again!")

        elif play == 3:
            print("Level Hard")
            print(x, "*", y)
            ans = int(input("= "))
            if ans == x * y:
                print("The answer is", x * y)
                print("Yes! You got it!")
                break
            else:
                print("Try again!")

        elif play == 4:
            print("Level Extreme")
            print(x, "/", y)
            ans = int(input("= "))
            if ans == x / y:
                print("The answer is", x / y)
                print("Yes! You got it!")
                break
            else:
                print("Try again!")
    else:
        print("thx for playing")
        break