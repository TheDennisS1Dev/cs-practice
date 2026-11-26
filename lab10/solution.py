import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    if (rows >= 0) and (columns >= 0):
        return np.arange(start=0, step=None, stop=rows*columns).reshape(rows, columns).tolist()

    return []

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    if not matrix:
        return []

    arr = np.asarray(matrix, dtype=float)
    return arr[row_start:(row_stop + 1), column_start:(column_stop + 1)].tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    if not matrix:
        return []

    arr = np.array(matrix, dtype=float)
    arr[row_start:(row_stop + 1), column_start:(column_stop + 1)] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    arr_matrix = np.asarray(matrix, dtype=float)
    arr_vector = np.asarray(vector, dtype=float)
    return (arr_matrix @ arr_vector).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    arr_left = np.asarray(left, dtype=float)
    arr_right = np.asarray(right, dtype=float)

    return (arr_left @ arr_right).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.asarray(matrix, dtype=float)
    return arr.T.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.asarray(matrix, dtype=float)
    b = np.asarray(matrix, dtype=float)
    return np.linalg.solve(a, b).tolist()

def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor, dtype=float)
    return np.mean(arr, axis=-1).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    first_point = np.asarray(first, dtype=float)
    second_point = np.asarray(second, dtype=float)
    return float(np.linalg.norm(first_point - second_point))
    
print(point_distance([0, 0], [1, 0]))