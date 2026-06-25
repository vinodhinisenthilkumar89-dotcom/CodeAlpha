import random
words = ["python", "coding", "hangman", "computer", "program"]
def display(word, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in word)
def hangman():
    word = random.choice(words)
    guessed = set()
    attempts = 6
    print("🎮 Welcome to Hangman!")   
    while attempts > 0:
        print(f"\n{display(word, guessed)}")
        print(f"Attempts left: {attempts} | Guessed: {', '.join(sorted(guessed))}")       
        guess = input("Enter a letter: ").lower()      
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        if guess in guessed:
            print("Already guessed that!")
            continue       
        guessed.add(guess)        
        if guess in word:
            print("✅ Correct!")
            if all(l in guessed for l in word):
                print(f"\n🎉 You won! The word was: {word}")
                return
        else:
            attempts -= 1
            print(f"❌ Wrong! {attempts} attempts left.")
    
    print(f"\n💀 Game over! The word was: {word}")
    hangman()

hangman()
