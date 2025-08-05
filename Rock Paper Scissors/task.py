import random

Rock = '''Rock
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

Paper = '''Paper
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

Scissors = '''Scissors
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''



while True:

     choice = [Rock, Paper, Scissors]#Groups variables in one list
     search = random.randint(0, 2)# a random int is chosen
     outcome = choice[search]# A random variable based on the placevalue of the item in the list is chosen by the computer

     insert = int(input("Enter a choice\n"
               " Type'0' for Rock\n"
               "Type '1'for Paper\n"
               "Type '2' for scissors\n"
                "Type '3' to exit game\n"
               ":   "))
     if insert < 0 or insert > 3:
         print("Please enter a valid number from 0 ,1 or 2")
         
     elif insert == 0:
         print(f'''You chose Rock:
         {Rock}

      The computer chose:
      {outcome}'''
          )
     elif insert == 1:
       print(f'''You chose Paper:
       {Paper}


     The computer chose:
     {outcome}''')

     elif insert == 2:
       print(f'''You chose Scissors:
       {Scissors}

        The computer chose:
         {outcome}''')

     elif insert == 3:
       print("Thanks for playing....Come by anytime.... ")
       break





     if insert == search:
      print("Its a Draw")
     elif insert == 0 and search == 2:
      print("You Win")
     elif insert == 1 and search == 0:
      print("You Win")
     elif insert == 2 and search == 1:
      print("You Win")
     else:
      print("You Loose...Computer Wins")



