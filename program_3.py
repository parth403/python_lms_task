#  Given an array of strings strs, group the anagrams together. You can return the answer in any order.

#  An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.


def str_anagram(strs):
    result={}
    
    for word in strs:
        key=''.join(sorted(word))
        
        if key in result:
            result[key].append(word)
        else:
            result[key]=[word]
    
    return list(result.values())
strs = ["eat","tea","tan","ate","nat","bat"]
print(str_anagram(strs))