#to make our work easier to work with dictionaries we use methods like keys(), values
#items(), get(), update(), pop(), del, popitem(), setdefault(), copy(), clear()

#function can work in an object a dictionary
#len(), type(), str(), list(), sorted(), sum(), max(), min() etc

dictionary = {"cat": "chat", "dog": "chien", "horse": "cheval"}

for key in dictionary.keys(): #accessing name/key using keys() method
    print(key, "->", dictionary[key])


dictionary['cat'] = 'minou' #repalcaing the value of cat with minou
print(dictionary)
dictionary['swan'] = 'cygne' #adding new key
print(dictionary)
del dictionary['dog'] #removing the dog key
print(dictionary)
 
