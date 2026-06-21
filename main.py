from data import load_data
from analysis import view_all
from predictor import predict
from lessons import lesson

startups = load_data()

while True:

    print("\n======================")
    print("STARTUP GRAVEYARD")
    print("======================")

    print("1. View Startups")
    print("2. Risk Predictor")
    print("3. Founder Lesson")
    print("4. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        view_all(startups)

    elif choice == "2":
        predict()

    elif choice == "3":
        lesson()

    elif choice == "4":
        break

    else:
        print("Invalid Choice")