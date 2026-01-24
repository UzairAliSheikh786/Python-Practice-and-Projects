# #FINDING WORD IN FILE
with open("fillings file.txt","r") as f:
    text=f.read()
    print(text)
    if "Uzair" in text:
        print("FOUNDED")
    else:
        print("NOT FOUNDED")
#update high score in file
def game():
    # Dummy function – assume score returned after game
    score = int(input("Enter your score: "))
    return score

# Step 1: Call game and get score
score = game()

# Step 2: Read previous high score from file
f = open("Hi-score.txt", "r")
hiscore = f.read()
f.close()

# Step 3: Handle blank file (if needed)
if hiscore == "":
    hiscore = "0"

# Step 4: Compare and update if needed
if score > int(hiscore):
    print("New High Score!")
    f = open("Hi-score.txt", "w")
    f.write(str(score))
    f.close()
else:
    print("SOORY BUT HigH ScoreS ARE:", hiscore)
