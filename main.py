import random
import os
from game_data import data
from art import logo, vs


def format_data(account):
    """Format account data into printable string."""
    name = account["name"]
    description = account["description"]
    country = account["country"]
    return f"{name}, a {description}, from {country}"


def check_answer(guess, a_followers, b_followers):
    """Take the user guess and follower counts and returns if they got it right."""
    if a_followers > b_followers:
        return guess == "a"
    else:
        return guess == "b"


# 1. Inicializace (Před hrou)
print(logo)
score = 0
game_should_continue = True

# 2. První generování "Obhájce" (děláme jen jednou!)
account_a = random.choice(data)
account_b = random.choice(data)

# 3. Herní smyčka
while game_should_continue:
    # Posun: Pokud běžíme 2. a další kolo, account_a už máme z minula (jako vítěze)
    # Musíme jen zajistit, že account_b je nové a jiné než a.

    # "account_a" se stává tím, co bylo "account_b" v minulém kole?
    # NE. To uděláme až dole, pokud vyhraje.
    # Tady jen zajistíme, aby se A stalo B.

    account_a = account_b
    account_b = random.choice(data)

    while account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {format_data(account_a)}.")
    print(vs)
    print(f"Against B: {format_data(account_b)}.")

    # 4. Vstup
    guess = input("Who has more followers? Type 'A' or 'B': ").lower()

    # 5. Vyhodnocení
    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_correct = check_answer(guess, a_follower_count, b_follower_count)

    # 6. Výsledek a Posun
    # Čištění obrazovky pro lepší zážitek
    os.system("cls")
    print(logo)

    if is_correct:
        score += 1
        print(f"You're right! Current score: {score}.")
        # Tady nepotřebujeme 'account_a = account_b',
        # protože na začátku cyklu máme 'account_a = account_b'.
        # Python si pamatuje hodnoty.
    else:
        game_should_continue = False
        print(f"Sorry, that's wrong. Final score: {score}")
