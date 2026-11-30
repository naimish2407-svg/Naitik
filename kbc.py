#KBC GAME 
Question = {
    1: {
        "question": "Who's Google Ceo?",
        "Option" : ["A. Sundar Pichai","B. Leri page","C. Satya Nadela", "D. Narendra Modi"],
        "answer" : "A"
    },
    2: {
        "question": "India's First Ai Agent?",
         "Option" : ["A. Chatgpt","B. Gemini","C. Google+","D. Sarvam ai"],
         "answer" : "D"
         },
    3: {
        "question" : "When India Win's World Cup Match",
        "Option" : ["A. 4 Win ","B. 5 Win","C. 2 Win","D. 7 Win"],
        "answer" : "A"
         },
    4 :{
        "question" : "Virat Singh And Anushka Sarma  Going To Pani Tanki?",
        "Option": ["A. Meet","B. Google Ceo","C. Market","D. Taj Mahal"],
        "answer" : "A"
    },
    5 :{"question" : "What's Owner is You Tube Company",
        "Option" : ["A. Google","B. Microsoft","C. self owner","D. Amazone"],
        "answer" : "A"
   }
}

money = 0
prizes = [100,500,600,4000,50000]
for i , value in enumerate(Question.values()):
    # Game Title 
    print("==================")
    print("=== KBC Startd ===")
    print("==================")

    print("\nQuestion", i + 1)
    print(value["question"])
    for option in value["Option"]:
        print(option)
    answer = input("Enter your answer (A/B/C/D) | Quit Game(Q): ").strip().upper()
    quitgame = "Q"
    if answer == value["answer"]:
        print("Your answer is correct")
        money = prizes[i]
        print("You won",money)
    elif quitgame == "Q":
        print("Your out in this game")
        break
        
    else:
        print("Your answer is wrong")
        break

print("\nGame is over")
print("Total Winning",money)
