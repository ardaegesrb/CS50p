sesli = "AEIOUaeiou"
final = ""
word = input("Input: ")

for i in word:
    if i in sesli:
        continue
    
    else:
        final = final + i

print("Output:", final)
