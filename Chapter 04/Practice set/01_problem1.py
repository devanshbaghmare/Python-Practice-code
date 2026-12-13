'''write a program to create a dictionary of hindi word with values as their english
translation.prorvide user with an option to look it up!'''

translate={
    "टाइपिंग की गलती": "Typo",
    "इकट्ठा करना": "Gather",
    "मजबूत करना": "Reinforce",
    "सफलता": "Success",
    "ज्ञान": "Knowledge"
}
print("🔍 Hindi to English Dictionary")
word = input("enter word:")

if word in translate:
    print(f"👉 English Translation:{translate[word]}")
else:
    print("word not found")
