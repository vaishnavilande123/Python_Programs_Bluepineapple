#Write a python function to remove first and last occurrence of a given character from the string.

def removeCharacter(text, character):
    firstOccurenceIndex = text.find(character)

    if firstOccurenceIndex != -1:          #if character not found dont execute
        lastOccurenceIndex = text.rfind(character)
        newText = text[ : firstOccurenceIndex] + text[firstOccurenceIndex + 1 : lastOccurenceIndex] + text[lastOccurenceIndex + 1 : ]
        return newText

    return text 
    


text = input("Enter a text: ")
character = input("Enter a character to remove: ")

print("After removing first and last occurence: " ,removeCharacter(text, character))
