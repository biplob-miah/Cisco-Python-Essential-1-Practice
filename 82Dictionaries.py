#this program is english to bangla translation. we used dictionaries here
dictionary = {
              "cat": "biral",
              "dog": "kukur",
              "horse": "ghora"
              }
words = ['cat', 'lion', 'horse']

for word in words:
    if word in dictionary:
        print(word, "->", dictionary[word])
    else:
        print(word, "is not in dictionary")
