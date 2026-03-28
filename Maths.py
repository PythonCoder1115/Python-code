import time
import os
import random

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

G = '\033[92m'
Y = '\033[93m'
R = '\033[91m'
C = '\033[96m'
B = '\033[94m'
W = '\033[0m'

clear_screen()

print(C + """
  __  __ _ _         _   _____      _     _ _ _      
 |  \/  (_) |       | | |  __ \    | |   (_) | |     
 | \  / |_| |_ _   _| | | |__) |___| |__  _| | | __ _ 
 | |\/| | | __| | | | | |  _  // _ \ '_ \| | | |/ _` |
 | |  | | | |_| |_| | | | | \ \ (_) | | | | | | | (_| |
 |_|  |_|_|\__|\__,_|_| |_|  \_\___/|_| |_|_|_|_|\__,_|
""" + W)

print(B + "           M A D E   B Y   M I T U L           " + W)
print("-" * 50)

Name = input(Y + 'Enter your name, hero: ' + W)
Age = input(Y + 'Enter your age: ' + W)

print(G + f"\nWelcome to the Arena, {Name}! Level {Age} unlocked.\n" + W)
time.sleep(1)

F = input(C + 'Do you fear the power of Numbers? (Yes/No): ' + W).strip().lower()

win = False

if F == 'yes':
    print(C + '\n[ MISSION: BRAVERY ]' + W)
    G_val = input(Y + 'Quick! What is 4 + 3? : ' + W)
    if G_val == '7':
        print(G + "★ NICE! The minor goblin fled. ★" + W)
        win = True
    else:
        print(R + "The goblin stole your gold!" + W)
else:
    print(C + '\n[ MISSION: THE GENIUS ]' + W)
    M = input(Y + 'Answer or perish! What is 12 x 12? : ' + W)
    if M == '144':
        print(G + "✔ ACCESS GRANTED! You bypassed the gate." + W)
        win = True
    else:
        print(R + "ACCESS DENIED! You triggered the alarm." + W)

if win:
    print(R + "\n!!! WARNING: BOSS FIGHT DETECTED !!!" + W)
    print(Y + "The Math Titan appears! You have 5 seconds to solve his riddle..." + W)
    time.sleep(2)
    
    num1 = random.randint(10, 20)
    num2 = random.randint(10, 20)
    correct = num1 + num2
    
    print(C + f"\nBOSS QUESTION: What is {num1} + {num2}?" + W)
    
    start_time = time.time()
    boss_ans = input(Y + "TYPE FAST: " + W)
    end_time = time.time()
    
    if (end_time - start_time) > 10:
        print(R + "\nTOO SLOW! The Titan crushed you. Time taken: " + str(round(end_time - start_time, 2)) + "s" + W)
    elif boss_ans == str(correct):
        print(G + """
           ___________
          '._==_==_=_.'
          .-\:      /-.
         | (|:.     |) |
          '-|:.     |-'
            \::.    /
             '::. .'
               ) (
             _.' '._
            `-------`
        """ + W)
        print(G + f"ULTIMATE VICTORY! {Name}, the Titan has fallen!" + W)
    else:
        print(R + f"\nWRONG! The correct answer was {correct}. The Titan laughs at you." + W)

print(B + "\nThanks for playing the Mitul Rohilla Edition!" + W)
