with open ("full bigram list.txt", "r") as f:
    bigram_list = str(f.read()).split(" ")

bigram_dictionary = {}

#initializes the dictionary entries
for item in bigram_list:
    bigram_dictionary[item] = 0

#counts the items using the dictionary entries
for item in bigram_list:
    bigram_dictionary[item] += 1

alphabet = "qwertyuiopasdfghjklzxcvbnm"

#items found from the previous set
del bigram_dictionary["n-"]
del bigram_dictionary["-m"]
del bigram_dictionary["l-"]
del bigram_dictionary["-t"]
del bigram_dictionary["h-"]
del bigram_dictionary["-p"]
del bigram_dictionary["e-"]
del bigram_dictionary["-s"]
del bigram_dictionary["-u"]
del bigram_dictionary["g-"]
del bigram_dictionary["o'"]
del bigram_dictionary["'c"]
del bigram_dictionary["d-"]
del bigram_dictionary["-f"]
del bigram_dictionary["t-"]
del bigram_dictionary["-w"]
del bigram_dictionary["o-"]
del bigram_dictionary["-c"]
del bigram_dictionary["-b"]

#finds any remaining items that are not a combination of two letters
for item in bigram_dictionary.keys():
    counter = 0
    if len(item) == 2:
        if item[0] in alphabet:
            counter += 1
        if item[1] in alphabet:
            counter += 1
        if counter == 2:
            1+1
        else:
            print(item)
    else:
        print(item)
