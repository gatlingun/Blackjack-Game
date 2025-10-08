import tkinter as tk
from tkinter import messagebox
import random
from time import sleep

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
        
    def __str__(self):
        return f"{self.rank}{self.suit}"
    
    def value(self):
        if self.rank in ['J', 'Q', 'K']:
            return 10
        elif self.rank == 'A':
            return 11
        else:
            return int(self.rank)

class Deck:
    suits = ['♠', '♥', '♦', '♣']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in self.suits for rank in self.ranks]
        self.shuffle()
    
    def shuffle(self):
        random.shuffle(self.cards)
    
    def deal(self):
        return self.cards.pop() if self.cards else None

class Hand:
    def __init__(self):
        self.cards = []
    
    def add_card(self, card):
        self.cards.append(card)
    
    def value(self):
        total = sum(card.value() for card in self.cards)
        aces = sum(1 for card in self.cards if card.rank == 'A')
        
        while total > 21 and aces:
            total -= 10
            aces -= 1
        
        return total
    
    def is_busted(self):
        return self.value() > 21
    
    def is_blackjack(self):
        return len(self.cards) == 2 and self.value() == 21

class BlackjackGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Blackjack")
        self.root.geometry("800x600")
        self.root.configure(bg='#0d5c0d')
        
        self.balance = 1000
        self.bet = 0
        self.deck = None
        self.player_hand = None
        self.dealer_hand = None
        self.game_active = False
        self.dealer_hidden = True
        
        self.create_widgets()
    
    def create_widgets(self):
        # Title
        title = tk.Label(self.root, text="♠ BLACKJACK ♥", font=('Arial', 32, 'bold'), 
                        bg='#0d5c0d', fg='gold')
        title.pack(pady=20)
        
        # Balance display
        self.balance_label = tk.Label(self.root, text=f"Balance: ${self.balance}", 
                                     font=('Arial', 18), bg='#0d5c0d', fg='white')
        self.balance_label.pack()
        
        # Dealer section
        dealer_frame = tk.Frame(self.root, bg='#0d5c0d')
        dealer_frame.pack(pady=20)
        
        tk.Label(dealer_frame, text="Dealer", font=('Arial', 16, 'bold'), 
                bg='#0d5c0d', fg='white').pack()
        
        self.dealer_cards_label = tk.Label(dealer_frame, text="", font=('Arial', 24), 
                                          bg='#0d5c0d', fg='white')
        self.dealer_cards_label.pack()
        
        self.dealer_value_label = tk.Label(dealer_frame, text="", font=('Arial', 14), 
                                          bg='#0d5c0d', fg='lightgray')
        self.dealer_value_label.pack()
        
        # Player section
        player_frame = tk.Frame(self.root, bg='#0d5c0d')
        player_frame.pack(pady=20)
        
        tk.Label(player_frame, text="You", font=('Arial', 16, 'bold'), 
                bg='#0d5c0d', fg='white').pack()
        
        self.player_cards_label = tk.Label(player_frame, text="", font=('Arial', 24), 
                                          bg='#0d5c0d', fg='white')
        self.player_cards_label.pack()
        
        self.player_value_label = tk.Label(player_frame, text="", font=('Arial', 14), 
                                          bg='#0d5c0d', fg='lightgray')
        self.player_value_label.pack()
        
        # Betting section
        bet_frame = tk.Frame(self.root, bg='#0d5c0d')
        bet_frame.pack(pady=20)
        
        tk.Label(bet_frame, text="Bet:", font=('Arial', 14), 
                bg='#0d5c0d', fg='white').pack(side=tk.LEFT, padx=5)
        
        self.bet_entry = tk.Entry(bet_frame, font=('Arial', 14), width=10)
        self.bet_entry.pack(side=tk.LEFT, padx=5)
        self.bet_entry.insert(0, "50")
        
        # Chip buttons
        chip_frame = tk.Frame(self.root, bg='#0d5c0d')
        chip_frame.pack(pady=5)
        
        for amount in [10, 25, 50, 100]:
            btn = tk.Button(chip_frame, text=f"${amount}", font=('Arial', 10), 
                          command=lambda a=amount: self.add_chip(a), 
                          bg='#d4af37', fg='black', width=5)
            btn.pack(side=tk.LEFT, padx=3)
        
        # Action buttons
        button_frame = tk.Frame(self.root, bg='#0d5c0d')
        button_frame.pack(pady=20)
        
        self.deal_button = tk.Button(button_frame, text="DEAL", font=('Arial', 14, 'bold'), 
                                    command=self.deal_cards, bg='#228b22', fg='white', 
                                    width=10, height=2)
        self.deal_button.pack(side=tk.LEFT, padx=5)
        
        self.hit_button = tk.Button(button_frame, text="HIT", font=('Arial', 14, 'bold'), 
                                   command=self.hit, bg='#4169e1', fg='white', 
                                   width=10, height=2, state=tk.DISABLED)
        self.hit_button.pack(side=tk.LEFT, padx=5)
        
        self.stand_button = tk.Button(button_frame, text="STAND", font=('Arial', 14, 'bold'), 
                                     command=self.stand, bg='#dc143c', fg='white', 
                                     width=10, height=2, state=tk.DISABLED)
        self.stand_button.pack(side=tk.LEFT, padx=5)
        
        # Message label
        self.message_label = tk.Label(self.root, text="Place your bet and deal!", 
                                     font=('Arial', 16, 'bold'), bg='#0d5c0d', fg='yellow')
        self.message_label.pack(pady=10)
    
    def add_chip(self, amount):
        current = self.bet_entry.get()
        try:
            current_val = int(current) if current else 0
            self.bet_entry.delete(0, tk.END)
            self.bet_entry.insert(0, str(current_val + amount))
        except ValueError:
            self.bet_entry.delete(0, tk.END)
            self.bet_entry.insert(0, str(amount))
    
    def deal_cards(self):
        try:
            self.bet = int(self.bet_entry.get())
            if self.bet <= 0:
                messagebox.showerror("Invalid Bet", "Bet must be positive!")
                return
            if self.bet > self.balance:
                messagebox.showerror("Insufficient Funds", "You don't have enough money!")
                return
        except ValueError:
            messagebox.showerror("Invalid Bet", "Please enter a valid number!")
            return
        
        self.deck = Deck()
        self.player_hand = Hand()
        self.dealer_hand = Hand()
        self.game_active = True
        self.dealer_hidden = True
        
        # Deal initial cards
        self.player_hand.add_card(self.deck.deal())
        self.dealer_hand.add_card(self.deck.deal())
        self.player_hand.add_card(self.deck.deal())
        self.dealer_hand.add_card(self.deck.deal())
        
        self.update_display()
        
        # Check for blackjack
        if self.player_hand.is_blackjack():
            self.dealer_hidden = False
            self.update_display()
            if self.dealer_hand.is_blackjack():
                self.end_game("Push! Both have Blackjack!", 0)
            else:
                self.end_game("BLACKJACK! You win!", int(self.bet * 1.5))
            return
        
        self.deal_button.config(state=tk.DISABLED)
        self.hit_button.config(state=tk.NORMAL)
        self.stand_button.config(state=tk.NORMAL)
        self.message_label.config(text="Hit or Stand?", fg='yellow')
    
    def hit(self):
        self.player_hand.add_card(self.deck.deal())
        self.update_display()
        
        if self.player_hand.is_busted():
            self.dealer_hidden = False
            self.update_display()
            self.end_game("BUST! You lose!", -self.bet)
    
    def stand(self):
        self.dealer_hidden = False
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)
        
        # Dealer plays
        self.root.update()
        self.root.after(500)
        
        while self.dealer_hand.value() < 17:
            self.dealer_hand.add_card(self.deck.deal())
            self.update_display()
            self.root.update()
            self.root.after(500)
        
        # Determine winner
        player_val = self.player_hand.value()
        dealer_val = self.dealer_hand.value()
        
        if self.dealer_hand.is_busted():
            self.end_game("Dealer busts! You win!", self.bet)
        elif player_val > dealer_val:
            self.end_game("You win!", self.bet)
        elif player_val < dealer_val:
            self.end_game("Dealer wins!", -self.bet)
        else:
            self.end_game("Push! It's a tie!", 0)
    
    def end_game(self, message, winnings):
        self.balance += winnings
        self.balance_label.config(text=f"Balance: ${self.balance}")
        
        if winnings > 0:
            self.message_label.config(text=f"{message} (+${winnings})", fg='lime')
        elif winnings < 0:
            self.message_label.config(text=f"{message} (-${abs(winnings)})", fg='red')
        else:
            self.message_label.config(text=message, fg='yellow')
        
        self.game_active = False
        self.hit_button.config(state=tk.DISABLED)
        self.stand_button.config(state=tk.DISABLED)
        self.deal_button.config(state=tk.NORMAL)
        
        if self.balance <= 0:
            messagebox.showinfo("Game Over", "You're out of money! Starting fresh with $1000.")
            self.balance = 1000
            self.balance_label.config(text=f"Balance: ${self.balance}")
    
    def update_display(self):
        # Display dealer cards
        if self.dealer_hidden:
            dealer_cards = f"{self.dealer_hand.cards[0]}  🂠"
            dealer_value = "?"
        else:
            dealer_cards = "  ".join(str(card) for card in self.dealer_hand.cards)
            dealer_value = f"Value: {self.dealer_hand.value()}"
        
        self.dealer_cards_label.config(text=dealer_cards)
        self.dealer_value_label.config(text=dealer_value)
        
        # Display player cards
        player_cards = "  ".join(str(card) for card in self.player_hand.cards)
        player_value = f"Value: {self.player_hand.value()}"
        
        self.player_cards_label.config(text=player_cards)
        self.player_value_label.config(text=player_value)

if __name__ == "__main__":
    root = tk.Tk()
    game = BlackjackGUI(root)
    root.mainloop()