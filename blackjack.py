import random

# --------------------
# Card and Deck Classes
# --------------------

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank} of {self.suit}"

    @property
    def value(self):
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)

class Deck:
    def __init__(self):
        suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
        self.cards = [Card(s, r) for s in suits for r in ranks]
        self.shuffle()

    def shuffle(self):
        random.shuffle(self.cards)

    def deal_card(self):
        return self.cards.pop()

# --------------------
# Hand Class
# --------------------

class Hand:
    def __init__(self, bet=0):
        self.cards = []
        self.bet = bet

    def add_card(self, card):
        self.cards.append(card)

    def total(self):
        total = sum(card.value for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'A')
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def display(self, show_all=True):
        if show_all:
            return ', '.join(str(card) for card in self.cards)
        else:
            return f"{self.cards[0]}, [Hidden]"

    def can_split(self):
        return len(self.cards) == 2 and self.cards[0].rank == self.cards[1].rank

# --------------------
# Player and Dealer
# --------------------

class Player:
    def __init__(self, name='Player', money=1000):
        self.name = name
        self.money = money
        self.hands = []

    def place_bet(self):
        while True:
            try:
                bet = int(input(f"{self.name}, you have ${self.money}. Enter your bet: "))
                if 0 < bet <= self.money:
                    return bet
                print("Invalid bet.")
            except ValueError:
                print("Please enter a number.")

    def play_hand(self, deck, hand_index=0):
        hand = self.hands[hand_index]
        doubled_down = False

        while True:
            print(f"\n{self.name}'s Hand #{hand_index + 1}: {hand.display()} (Total: {hand.total()})")
            if hand.total() >= 21:
                break

            options = ['(h)it', '(s)tand']
            if not doubled_down and len(hand.cards) == 2 and hand.bet * 2 <= self.money:
                options.append('(d)ouble down')
            if not doubled_down and hand.can_split() and hand.bet <= self.money:
                options.append('s(p)lit')

            move = input(f"Choose: {', '.join(options)}: ").strip().lower()
            if move == 'h':
                hand.add_card(deck.deal_card())
            elif move == 's':
                break
            elif move == 'd' and '(d)ouble down' in options:
                self.money -= hand.bet
                hand.bet *= 2
                hand.add_card(deck.deal_card())
                doubled_down = True
                break
            elif move == 'p' and 's(p)lit' in options:
                self.split_hand(hand_index, deck)
                break
            else:
                print("Invalid input.")

    def split_hand(self, hand_index, deck):
        hand = self.hands[hand_index]
        if not hand.can_split():
            print("Cannot split this hand.")
            return
        if self.money < hand.bet:
            print("Not enough money to split.")
            return

        self.money -= hand.bet
        new_hand = Hand(bet=hand.bet)
        new_hand.add_card(hand.cards.pop())
        hand.add_card(deck.deal_card())
        new_hand.add_card(deck.deal_card())
        self.hands.append(new_hand)
        print("Hand split successfully.")

class Dealer(Player):
    def __init__(self):
        super().__init__('Dealer')

    def play_turn(self, deck):
        hand = self.hands[0]
        while hand.total() < 17:
            hand.add_card(deck.deal_card())

# --------------------
# Game Manager
# --------------------

class BlackjackGame:
    def __init__(self):
        self.deck = Deck()
        self.player = Player()
        self.dealer = Dealer()

    def play_game(self):
        print("Welcome to Advanced Blackjack!")
        try:
            self.player.money = int(input("Enter your starting money: "))
        except ValueError:
            self.player.money = 1000
            print("Invalid input. Starting money set to $1000.")

        while self.player.money > 0:
            self.deck = Deck()
            self.player.hands = []
            self.dealer.hands = [Hand()]

            bet = self.player.place_bet()
            self.player.money -= bet
            player_hand = Hand(bet=bet)
            self.player.hands.append(player_hand)

            # Initial deal
            for _ in range(2):
                player_hand.add_card(self.deck.deal_card())
                self.dealer.hands[0].add_card(self.deck.deal_card())

            print(f"\nDealer's hand: {self.dealer.hands[0].display(show_all=False)}")

            for i in range(len(self.player.hands)):
                self.player.play_hand(self.deck, i)

            print(f"\nDealer's hand: {self.dealer.hands[0].display()} (Total: {self.dealer.hands[0].total()})")
            self.dealer.play_turn(self.deck)

            dealer_total = self.dealer.hands[0].total()
            for i, hand in enumerate(self.player.hands):
                player_total = hand.total()
                print(f"\nResult for Hand #{i + 1}:")
                print(f"Player: {player_total}, Dealer: {dealer_total}")
                if player_total > 21:
                    print("You busted.")
                elif dealer_total > 21 or player_total > dealer_total:
                    print("You win!")
                    self.player.money += hand.bet * 2
                elif player_total == dealer_total:
                    print("Push. Bet returned.")
                    self.player.money += hand.bet
                else:
                    print("Dealer wins.")

            print(f"\nCurrent balance: ${self.player.money}")
            if self.player.money <= 0:
                print("You're out of money. Game over.")
                break

            again = input("Play another round? (y/n): ").strip().lower()
            if again != 'y':
                break

        print("Thanks for playing!")

# --------------------
# Run Game
# --------------------

if __name__ == "__main__":
    BlackjackGame().play_game()
