'''
    A python program to group anagrams together given an array of strings
'''
from collections import defaultdict

def group_anagrams(strs):
    '''
        Takes in a list of strs and 
        returns a list of anagrams 
        grouped together.
    '''
    anagrams = defaultdict(list)
    for word in strs:
        sorted_word = str(sorted(word))
        anagrams[sorted_word].append(word)
    
    grouped_anagrams = []
    for value in anagrams.values():
        grouped_anagrams.append(value)
        
    return grouped_anagrams

if __name__ == "__main__":
    strs1 = ["eat","tea","tan","ate","nat","bat"]
    print(group_anagrams(strs1))
    
    strs2 = [""]
    print(group_anagrams(strs2))
    
    strs3 = ["a"]
    print(group_anagrams(strs3))
    