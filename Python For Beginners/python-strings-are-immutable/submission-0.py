def remove_fourth_character(word: str) -> str:
    before_fourth_character = word[0:3]
    after_fourth_character = word[4:]
    
    new_word = before_fourth_character + after_fourth_character
    return(new_word)


# do not modify below this line
print(remove_fourth_character("NeetCode"))
print(remove_fourth_character("Hello"))
