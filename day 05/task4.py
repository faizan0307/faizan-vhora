usernames = ["faiz", "vishl123", "admin", "faizan", "sahil"]

result = list(filter(lambda name: len(name) >= 6, usernames))

print("Valid Usernames:", result)
