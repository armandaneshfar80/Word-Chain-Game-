import time

start_time = time.time()
tedad_player1 = 0
tedad_player2 = 0
user_word = []

while True:
    if time.time() - start_time > 60:
        print("time up ⏰")
        break
    player1 = str(input("enter your word1  ❤❤❤❤😁😁😁🤦‍♀️ = "))
    if player1 == int(0):
        print("player 1 is lose and player 2 is win")
        break
    if player1 in user_word:
        print("player 1 is lose again word")
        break
    user_word.append(player1)
    
    x = player1[-1::]
    print(f"harf akhar word ghabli 👍👏❤🤞🤷‍♂️ = {x}")
    tedad_player1 +=1
    
    player2 = str(input("enter your word2 ="))
    if player2 == int(0):
        print("player 2 is out play and player 1 is win")
        break
    if player2 in user_word:
        print("player 2 is lose again word")
        break
    user_word.append(player2)
    y = player2[-1::]
    print(f"harf akhar word ghabli = {y}")
    tedad_player2 +=1
    
   
    

print(f"tedad player 1 = {tedad_player1}")
print(f"tedad player 2 = {tedad_player2}")
print(x)
print(y)

print("natije player ==")


if tedad_player2 > tedad_player1:
        print("player 2 is win 🤣😂👍")
if tedad_player1 > tedad_player2:
        print("player 1 is win 👏✌😘😊")
if tedad_player1 == tedad_player2:
        print("player 1 and player 2 is equle 👏👍🙌💕")