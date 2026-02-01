import random

def luhn_checksum(card_number):
    def digits_of(n):
        return [int(d) for d in str(n)]
    digits = digits_of(card_number)
    odd_digits = digits[-1::-2]
    even_digits = digits[-2::-2]
    checksum = 0
    checksum += sum(odd_digits)
    for d in even_digits:
        checksum += sum(digits_of(d*2))
    return checksum % 10

def generate_card_number():
    while True:
        card_number = random.randint(1000000000000000, 9999999999999999)
        if luhn_checksum(card_number) == 0:
            return card_number

def main():
    print("Generating fake debit card number...")
    card_number = generate_card_number()
    print(f"Fake Debit Card Number: {card_number}")

if __name__ == "__main__":
    main()
