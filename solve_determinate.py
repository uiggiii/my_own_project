class FormError(Exception):
    pass

class matrix:

    def __init__(self, *vectors):

        self.matrix = list(vectors)
        self.lines = []

        for i in range(len(self.matrix)):
            self.lines.append(list(self.matrix[j][i] for j in range(len(self.matrix))))

    def __str__(self):
        return str(self.matrix)

    def len(self):
        return len(self.matrix)
        
    def validate(self):
        for i in range(self.len()):
            if len(self.matrix[i]) != self.len():
                return False
        return True 

    def sub_matrix(self, x, y):
        helper = list((self.matrix[i][:y] + self.matrix[i][y+1:]) for i in range(self.len()))
        helper.pop(x)
        return matrix(*helper)
    
    def solve_det(self):
        sum = 0
        if not self.validate():
            raise FormError('only n*n matrix have a determinate value')

        if self.len() == 1:
            return self.matrix[0][0]

        elif self.len() == 2:
            return self.matrix[0][0]*self.matrix[1][1] - self.matrix[0][1]*self.matrix[1][0]

        else:
            for i in range(self.len()):
                sum += ((-1)**i) * self.matrix[0][i] * self.sub_matrix(0, i).solve_det()
            return sum




# eg1
c1 = [1, 5, 7, 6]
c2 = [2, 0 ,7, 1]
c3 = [0, 0, 5, 3]
c4 = [4, 5 ,1 ,0]

m1 = matrix(c1, c2, c3, c4)
print(m1)
print(m1.solve_det())

# eg2
m2 = [[3, 8, -3, -1, 1],
      [-3, 3, -4, 4, -1],
      [3, 8, 5, -3, -4],
      [4, 4, 5, -2, 0],
      [-4, 3, 6, -4, 4]]
print(matrix(*m2).solve_det())