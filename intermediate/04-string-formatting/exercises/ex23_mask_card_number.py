# Hide all but the last 4 digits of a (made-up) card number
card = "1234567812345678"
last_four = card[-4:]
hidden = "*" * (len(card) - 4)
print(f"{hidden}{last_four}")   # ************5678
