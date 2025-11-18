def two_letter_combinations(n):
    for first_char in n:
        for second_char in n:
            yield first_char + second_char
        

        
char_list = ["a","b","c", "d", "e"]

"""
OUTER LOOP, LOOP THROUGH EACH LETTER
    INNER LOOP, LOOP THROUGH EACH LETTER
    MAKE THEM A STRING
    APPEND TO LIST
PRINT LIST    
"""

for combinaition in two_letter_combinations(char_list):
    
    print(combinaition)

     


"""





"""     