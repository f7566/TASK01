def are_anagrams(s1, s2):
    return sorted(s1) == sorted(s2)
word1 = input(" enter the word ")
word2 = input(" enter the word ")
if are_anagrams(word1, word2):
    print(f'"{word1}" and "{word2}" are anagrams.')
else:
    print(f'"{word1}" and "{word2}" are not anagrams.')
    