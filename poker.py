import random
def deal():
    cards = []
    patterns = ["♤","♡","♢","♧"]
    for pattern in patterns:
        for num in range(1,14):
            cards.append(pattern+" "+str(num))
    random.shuffle(cards)
    print(cards)
    player1 = cards[:5]
    player2 = cards[5:10]
    player3 = cards[10:15]
    dealer = cards[15:20]
    return player1,player2,player3,dealer
deal()
