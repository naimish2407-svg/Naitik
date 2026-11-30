import random
import time
def check():        
    while True:
        user = int(input("Enter your snake(1)Water(2)Gun(3)"))
        print('Computer has Decide processng')
        time.sleep(1)
        com = random.randint(1,3)
        print('==== GAME HAS STARTED ====')
        
        if (user) == 1 and com == 2:
            print('User Win🤩',user)
            print('Com Loss😨',com)
            break

        elif (user) == 2 and com == 1:
            print('Computer win🤩',com)
            print('User Loss😨',user)

        elif (user) == 1 and com == 1:
            print('Draw Game💀')
            print(f'user:{user} Com{com}')
            

        elif (user) == 2 and com == 2:
            print('Draw Game💀')
            print(f'User:{user} Com:{com} ')


        elif (user) == 3 and com == 3:
            print('Draw Game💀')
            print(f'user:{user} Com:{com}')

        elif (user) == 3 and com ==1:
            print('User Loss😨')
            print('Computer Win🤩')

        elif (user) == 2 and com == 3:
            print('User Win🤩',user)
            print('Com Loss😨',com)
            break
        elif (user) == 3 and com == 2:
            print('User Win🤩',user)
            print('Com Loss😨',com)
            break
        elif (user) == 1 and com == 3:
            print('Com win🤩',com)
            print('user Loss😨',user)
check()
