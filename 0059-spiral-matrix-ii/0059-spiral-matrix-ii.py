class Solution:
    def generateMatrix(self, n: int) -> list[list[int]]:
        mat = [[0]*n for _ in range(n)]
        top,bot,left,right = 0,n-1,0,n-1
        val = 1

        while top<= bot and left <= right:
            for i in range(left,right+1):
                mat[top][i] = val
                val+=1
            top +=1

            for i in range(top,bot+1):
                mat[i][right] = val
                val +=1
            right -=1

            if top <= bot:
                for i in range(right,left-1,-1):
                    mat[bot][i] = val
                    val +=1
                bot -=1

            if left <= right:
                for i in range(bot,top-1,-1):
                    mat[i][left] = val
                    val +=1
                left +=1
        return mat