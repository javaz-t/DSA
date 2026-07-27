class Solution(object):
    def validPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        if len(s)==1:
            return True
        def isPalidrome(l,r):
            left, right = l, r
            while (left<right):
                if s[left]!=s[right]:
                    return False
                left=left+1
                right=right-1
            return True
          
        l,r = 0,len(s)-1
        
        while(l<r):
            if s[l]==s[r]:
                l+=1
                r-=1
            else:
                return (isPalidrome(l,r-1) or isPalidrome(l+1,r)) 
               
        return True

          