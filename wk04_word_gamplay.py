secret_word = "crown"


print("Welcome to the word guessing game!")
print()
guess = input("What is your guess? ")

underscore = secret_word
guess_count = 1

while guess.lower() != secret_word:
    if len(guess) != len(secret_word):
        print(f"Your guess must be {len(secret_word)} letters long")
    else:
        hint = ""
        for index, letter in enumerate(guess):
            if letter == secret_word[index]:
                hint += letter.upper()   
            elif letter in secret_word:
                hint += letter.lower()
            else:
                hint += "_"
        print("Your hint is:", hint)


    guess = input("What is your guess? ")
    guess_count = guess_count + 1



print("congratulations! you guessed it.")
print(f"it only took you {guess_count} guesses")




    
        
        



    #         input("your hint is _ _ _ _ _")
    #         print("What is your guess? ")
    #   if guess.lower() == secret_word.lower():
    #     print(letter.upper())


# while guess != secret_word:
#         input("What is your guess? ")
#         guess_count = guess_count + 1
        
# if guess == secret_word:
#     print("congratulations! you guessed it.")
  
# print(f"it only took you {guess_count} guesses")



