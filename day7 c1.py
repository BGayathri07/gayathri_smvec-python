a=input()
vowel=0
consonats=0
for ch in a:
    if ch.isalpha():
        if ch.lower() in "aeiou":
            vowel+=1
        else:
            consonats+=1
print("vowels:",vowel)
print("consonant:",consonants)
