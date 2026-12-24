class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res=[]
        m=(len(matrix))
        n=len(matrix[0])

        top=0
        bottom=m-1
        left=0
        right=n-1

        while top <=bottom and left <= right:
            for j in range(left,right+1):
                res.append(matrix[top][j])
            top+=1
            
            for i in range(top,bottom+1):
                res.append(matrix[i][right])
            right-=1
            
            if top <= bottom:
                for i in range(right,left-1,-1):
                    res.append(matrix[bottom][i])
                bottom-=1

            if left <=right:
                for j in range(bottom,top-1,-1):
                    res.append(matrix[j][left])
                left+=1

        return res