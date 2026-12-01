class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        for i in range(0, n+1):
            count = 0
            while i:
                count += i & 1
                i >>= 1
            ans.append(count)

        return ans
