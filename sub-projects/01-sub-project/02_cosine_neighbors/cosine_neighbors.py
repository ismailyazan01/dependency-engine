import math
import sys
from pathlib import Path

grandparent = Path(__file__).resolve().parent.parent
loader_folder = grandparent / "01_tf_idf_file_loader"

sys.path.insert(0, str(loader_folder))

import tf_idf_file_loader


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

def method_calls_two():
    top_n = 5
    tf_idf_matrix, words_by_column, documents = tf_idf_file_loader.method_calls(False)
    similarity_matrix = calculating_similarity(tf_idf_matrix)
    neighbors_matrix = top_n_neighbors(similarity_matrix, top_n)
    
    print(neighbors_matrix)
    print(len(tf_idf_matrix))
    print(len(documents))

    for doc_i in range(len(documents)):
        filename = documents[doc_i]["filename"]
        print(f"Files {filename}'s Top {len(neighbors_matrix[doc_i])} Neighbors:")
        for nth_neighbor_index in range(len(neighbors_matrix[doc_i])):
            score = neighbors_matrix[doc_i][nth_neighbor_index][2]
            neighbors_doc_index = neighbors_matrix[doc_i][nth_neighbor_index][1]
            neighbor_filename = documents[neighbors_doc_index]["filename"]
            print(f"{nth_neighbor_index + 1}.) File: {neighbor_filename}, Score: {score}")
        print("\n")

method_calls_two()
