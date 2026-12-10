class Solution:
    def isPalindrome(self, s: str) -> bool:
        #newstr=''
        #for i in s:
         #   if i.isalnum():
               # newstr+=i.lower()
        #return newstr==newstr[::-1]
        l = 0
        r = len(s) - 1
        while l < r:
            if not s[l].isalnum():
                l += 1
            elif not s[r].isalnum():
                r -= 1
            elif s[l].lower() != s[r].lower():
                return False
            else:
                l += 1
                r -= 1
        return True