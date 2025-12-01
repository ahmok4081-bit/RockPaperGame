#welcome message
user_score = 0
compueter_score = 0
print('welome to the paper rock scissors game')
#ask the user if they want to paly
playornot = input('type yes or no to play the game:').lower()
if playornot =='yes':
    print('ok lets start the game')
else:
    print('invalid input, please type yes or no only')
    
    
    #let the user type their choice 
    #ask the user do they still want to play
while True:
        user_input = input('type rock, paper or scissors or type q to quit the game:').lower()
    
        # computer will randomly select its choice
        import random
        choices = ['rock', 'paper', 'scissors']
        random_choice = random.choice(choices)
        # print the user chice and computer choice
        print('your choice is:', user_input)
        print('my choice is:', random_choice)
        #condition to check who wins
        if user_input == random_choice:
            print('its a tie')
        elif user_input == 'rock' and random_choice == 'scissors':
            print('you win')
            user_score +=1
        elif user_input == 'paper' and random_choice == 'rock':
            print('you win')
            user_score +=1
        elif user_input == 'scissors' and random_choice == 'paper':
            print('you win')
            user_score +=1
        elif user_input == 'scissors' and random_choice == 'rock':
            print('I win')
            compueter_score +=1
        elif user_input == 'rock' and random_choice == 'paper':
            print('I win')
            compueter_score +=1
        elif user_input == 'paper' and random_choice == 'scissors':
            print('I win')
            compueter_score +=1
        elif user_input == 'q':
            print('thanks for playing the game')
            print('your score is:', user_score)
            print('my score is:', compueter_score)
            break
            
            

    #print the winer