import random

userStr = input("Enter between rock 🧱, paper 📄 and scissors ✂️  :  ").lower()
userDict = {"rock":1, "paper":-1, "scissors":0}

if userStr not in userDict:
    print("❌ Invalid input! Please enter 'rock', 'paper', or 'scissors'.")
else:
    user = userDict[userStr]
    computer = random.choice([-1, 0, 1])

    revDict = {1:"Rock 🧱", -1:"Paper 📄", 0:"Scissors ✂️"}
    print(f"👤 User chose {revDict[user]} and 💻 Computer chose {revDict[computer]}!")

    if computer == user:
        print("🤝 It's a Tie!")
    else:
        if computer == 1 and user == -1:
            print("👤 User Won! 🏆")
        elif computer == 1 and user == 0:
            print("💻 Computer Won! 🏆")
        elif computer == -1 and user == 1:
            print("💻 Computer Won! 🏆")
        elif computer == -1 and user == 0:
            print("👤 User Won! 🏆")
        elif computer == 0 and user == -1:
            print("💻 Computer Won! 🏆")
        elif computer == 0 and user == 1:
            print("👤 User Won! 🏆")
        else:
            print("⚠️ Enter valid choices!")
