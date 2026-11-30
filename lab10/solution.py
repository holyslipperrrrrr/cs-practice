import numpy as np

def make_table(rows,columns):
    return np.arange(rows*columns).reshape(rows,columns).tolist()

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return np.array(matrix)[row_start: row_stop, column_start: column_stop].tolist()

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    res= np.array(matrix).copy()
    res[row_start: row_stop, column_start: column_stop]=value
    return res.tolist()

def matrix_vector_product(matrix, vector):
    return (np.array(matrix)@np.array(vector)).tolist()

def matrix_multiply(left, right):
    return (np.array(left) @ np.array(right)).tolist()

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()