import random
def play_game():
	print("Hello!, Welcome to the number guessing Game")
	print("Try to Guess a Number Between 1 to 100")
	game_number=random.randint(1,100)
	counter=0
	while True:
		try:
			inp_num=int(input("Enter a number: "))
		except ValueError:
			print("Enter a Valid Number")
			continue
		counter+=1
		if game_number==inp_num:
			print("You Guessed it Correct.")
			print(f"You Guessed it in {counter} moves.")
			restart_var=input("Do you want to play the game again(y/n): ")
			if restart_var=="y":
				play_game()
			else:
				break
		elif game_number>inp_num:
			print("Nah!, Its Greater.")
		elif game_number<inp_num:
			print("Nah!, Its Smaller.")

play_game()