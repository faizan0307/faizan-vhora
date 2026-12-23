words = ["orange", "ant", "banana", "ball", "dog", "bike"]

grouped = {}

for word in words:
    grouped.setdefault(word[0], []).append(word)

print(grouped)
