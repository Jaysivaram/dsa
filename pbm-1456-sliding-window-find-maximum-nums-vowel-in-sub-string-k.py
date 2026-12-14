# 1456. Maximum Number of Vowels in a Substring of Given Length
# Medium
# Topics
# premium lock icon
# Companies
# Hint
# Given a string s and an integer k, return the maximum number of vowel letters in any substring of s with length k.

# Vowel letters in English are 'a', 'e', 'i', 'o', and 'u'.

 

# Example 1:

# Input: s = "abciiidef", k = 3
# Output: 3
# Explanation: The substring "iii" contains 3 vowel letters.
# Example 2:

# Input: s = "aeiou", k = 2
# Output: 2
# Explanation: Any substring of length 2 contains 2 vowels.
# Example 3:

# Input: s = "leetcode", k = 3
# Output: 2
# Explanation: "lee", "eet" and "ode" contain 2 vowels.
 

# Constraints:

# 1 <= s.length <= 105
# s consists of lowercase English letters.
# 1 <= k <= s.length



def findMaximumNumVowelOfSubstring(str,k):


    vowels = {'a','e','i','o','u'}

    currentvowels = sum(1 for ch in str[:k] if ch in vowels)

    maxvowels = currentvowels

    
    for right in range(k,len(str)):

        if str[right] in vowels:
            currentvowels +=1

        if str[right-k] in vowels:
            currentvowels -=1


        maxvowels = max(maxvowels,currentvowels)


        if maxvowels == k:

            return maxvowels


    return maxvowels







print(findMaximumNumVowelOfSubstring('aeiou',4))