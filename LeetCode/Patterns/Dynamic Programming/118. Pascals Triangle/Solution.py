class Solution:
    def generate(self, numRows):

        pascal = [[0] * numRows for _ in range(numRows)]

        for i in range(numRows):
            for j in range(i + 1):

                if j == 0 or j == i:
                    pascal[i][j] = 1

                else:
                    pascal[i][j] = pascal[i-1][j-1] + pascal[i-1][j]

        result = []

        for i in range(numRows):
            result.append(pascal[i][:i+1])

        return result