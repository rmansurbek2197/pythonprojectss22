class Flashcard:
    def __init__(self, question, answer):
        self.question = question
        self.answer = answer

class FlashcardSystem:
    def __init__(self):
        self.flashcards = []

    def add_flashcard(self, question, answer):
        self.flashcards.append(Flashcard(question, answer))

    def view_flashcards(self):
        for i, flashcard in enumerate(self.flashcards):
            print(f"Flashcard {i+1}:")
            print(f"Question: {flashcard.question}")
            print(f"Answer: {flashcard.answer}")
            print()

    def quiz(self):
        score = 0
        for flashcard in self.flashcards:
            user_answer = input(f"Question: {flashcard.question}\nYour answer: ")
            if user_answer.lower() == flashcard.answer.lower():
                print("Correct!")
                score += 1
            else:
                print(f"Incorrect. The correct answer was {flashcard.answer}.")
        print(f"Quiz finished. Your score is {score}/{len(self.flashcards)}")

    def search_flashcards(self, keyword):
        found_flashcards = [flashcard for flashcard in self.flashcards if keyword.lower() in flashcard.question.lower() or keyword.lower() in flashcard.answer.lower()]
        if found_flashcards:
            for i, flashcard in enumerate(found_flashcards):
                print(f"Flashcard {i+1}:")
                print(f"Question: {flashcard.question}")
                print(f"Answer: {flashcard.answer}")
                print()
        else:
            print("No flashcards found.")

def main():
    system = FlashcardSystem()
    while True:
        print("1. Add flashcard")
        print("2. View flashcards")
        print("3. Take quiz")
        print("4. Search flashcards")
        print("5. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            question = input("Enter question: ")
            answer = input("Enter answer: ")
            system.add_flashcard(question, answer)
        elif choice == "2":
            system.view_flashcards()
        elif choice == "3":
            system.quiz()
        elif choice == "4":
            keyword = input("Enter search keyword: ")
            system.search_flashcards(keyword)
        elif choice == "5":
            break
        else:
            print("Invalid choice. Please choose a valid option.")

main()