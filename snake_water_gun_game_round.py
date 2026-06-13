import random

print("Welcome to Snake-Water-Gun Game!")
print("Enter 'exit' to leave game!\n")
choices = ["snake", "water", "gun"]
round = 0
user_score = computer_score = 0

while True:
    user_choice = input("Enter your choice (snake / water / gun) :").lower()
    
    if user_choice == "exit":
        print("Final score")
        print(f"User: {user_score} | Computer: {computer_score}")
        if user_score > computer_score:
            print("User won this game!")
        elif user_score < computer_score:
            print("Computer won this game!")
        else:    
            print("Game is draw!")
        print("Game over! Goodbye")
        break

    if user_choice != "snake" and user_choice != "water" and user_choice != "gun":
        print("Invalid choice!, Please enter snake or water or gun")
        continue

    compuer_choice = random.choice(choices)
    
    print(f"\nUser choose: {user_choice}")
    print(f"Computer choose: {compuer_choice}")

    round += 1

    print(f"\nRound{round} completed!")
    if user_choice == compuer_choice:
        print("It's draw!")
    
    elif (user_choice == "gun" and compuer_choice == "snake") or \
        (user_choice == "water" and compuer_choice == "gun") or \
        (user_choice == "snake" and compuer_choice == "water"):

        print("User wins this round!")
        user_score += 1
    else:
        print("Computer wins this rwound!")
        computer_score += 1

    print(f"Score -> User: {user_score} | Computer: {computer_score}\n")        

   
