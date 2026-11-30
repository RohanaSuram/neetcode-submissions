class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        arr = []
        for i in range(len(matrix[0])):
            temp = []
            for mat in matrix:
                temp.append(mat[i])
            arr.append(temp)
        return arr

