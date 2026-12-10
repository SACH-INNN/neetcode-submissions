class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashset=set()
        cnt=0
        j=0
        for i in range(len(s)):
            while s[i] in hashset:
                hashset.remove(s[j])
                j+=1
            hashset.add(s[i])
            cnt=max(cnt,i-j+1)
        return cnt