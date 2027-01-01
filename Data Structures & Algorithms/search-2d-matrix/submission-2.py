class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if  not matrix or not matrix[0]:
            return False
        m_i=len(matrix)-1
        m_j=len(matrix[0])-1      
        med_i=int(m_i//2)
        med_j=int(m_i//2)
        # start=0
      
        #     start=matrix[0][0]
        # end=matrix[m_i][m_j]
        # mid=matrix[med_i][med_j]
        # if target==start or target==end or target==mid:
        #     return True 
        # if target>mid:
        #     matrix=matrix[med_i:m_i][med_j:m_j]
        #     self.searchMatrix( matrix, target)
        # else :
        #     matrix=matrix[0:med_i][0:mid_j]
        #     self.searchMatrix(matrix , target)
        #we treat j first then we treat the i 
        #we fix the m-j and change the med_i untill we find the target i
        found=True
        left=0
        right=m_i 
        while left<=right:
            i = (left+right)//2
            if matrix[i][m_j]>target:
                right=i-1
            else:
                left=i+1
            if matrix[i][m_j]==target:
                return True
            # if matrix[i][m_j]<target and matrix[i+1][m_j]>target:
            #     m_i=i+1
            #     break
            # if matrix[i][m_j]>target and matrix[i-1][m_j]<target:
            #     m_i=i
            #     break
        row=left
        if row >= len(matrix):
            return False

        if matrix[row][0] > target:
            row -= 1

        if row < 0:
            return False

        #here we reach this place having fixed m_i tht we know tht this row is the solution row 

        left = 0
        right = m_j
        while left <=right:
            j=(left+right)//2
            if matrix[row][j] == target:
                return True
            if matrix[row][j] < target:
                left = j + 1
            else:
                right = j - 1
        return False

        