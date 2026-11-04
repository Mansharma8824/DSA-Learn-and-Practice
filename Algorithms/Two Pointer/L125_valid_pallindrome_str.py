class Solution(object):
    def isPalindrome(self, s):
        first = 0
        last = len(s) -1
        ignore = {" ", ":", ","}
        while first < last:
            while first < last and s[first] in ignore:
                first +=1
            while first < last and s[last] in ignore:
                last -=1
            if s[first].lower() != s[last].lower():
                return False
            first += 1
            last -= 1
        return True            
    
    


solution = Solution()

print(solution.isPalindrome("A man, a plan, a canal: Panama"))
        