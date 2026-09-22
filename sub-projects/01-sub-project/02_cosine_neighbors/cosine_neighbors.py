import math

def calculating_similarity(matrix):
    if len(matrix) <= 1:
        raise ValueError("Matrix must have a minimum of two rows.")
    similarity_matrix = []
    for row_i in range(len(matrix)):
        cur_sim_row = []
        for tf_idf_j in range(len(matrix)):
            if row_i == tf_idf_j:
                cur_sim_row.append(1)
                continue
            magnitude_i = magnituding(matrix[row_i])
            magnitude_j = magnituding(matrix[tf_idf_j])
            if magnitude_i * magnitude_j == 0:
                raise TypeError("Vectors must contain non-zero numbers.")
            i_j_dot = dotting(matrix[row_i], matrix[tf_idf_j])
            cur_sim_row.append((i_j_dot) / (magnitude_i * magnitude_j))
        similarity_matrix.append(cur_sim_row)
    return similarity_matrix
            
def magnituding(row):
    squared_sums = 0
    for val in row:
        squared_sums += val ** 2
    return math.sqrt(squared_sums)
    
def dotting(row1, row2):
    dotted = 0
    for x, y in zip(row1, row2):
        dotted += x*y
    return dotted
    
def top_n_neighbors(matrix, n):
    neighbors_matrix = []
    for row_i in range(len(matrix)):
        ith_nth_neighbors = []
        for sim_j in range(len(matrix)):
            if row_i != sim_j:
                ith_nth_neighbors.append((row_i, sim_j, matrix[row_i][sim_j]))
        ith_nth_neighbors = sorted(ith_nth_neighbors, key=lambda item: item[2], reverse=True)
        neighbors_matrix.append(ith_nth_neighbors[:n])
    return neighbors_matrix
