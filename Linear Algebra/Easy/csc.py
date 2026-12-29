def compressed_col_sparse_matrix(dense_matrix):
    """
    Convert a dense matrix into its Compressed Column Sparse (CSC) representation.

    :param dense_matrix: List of lists representing the dense matrix
    :return: Tuple of (values, row indices, column pointer)
    """
    values = []
    row_idx = []
    col_ptr = [0]
    for col in range(len(dense_matrix[0])):
        for row in range(len(dense_matrix)):
            value = dense_matrix[row][col]
            if value != 0:
                values.append(value)
                row_idx.append(row)
        col_ptr.append(len(values))
    return values, row_idx, col_ptr

    
dense_matrix = [
    [0, 0, 3, 0],
    [1, 0, 0, 4],
    [0, 2, 0, 0]
]

vals, row_idx, col_ptr = compressed_col_sparse_matrix(dense_matrix)
print(vals)