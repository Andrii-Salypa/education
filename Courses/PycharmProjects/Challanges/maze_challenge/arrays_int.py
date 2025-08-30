def array_of_ones(n):
    return [[1] * (i+1) for i in range(n)]

    # arr = []
    # ones = [1]
    # for i in range(n):
    #     arr.append(ones * (i+1))
    # return arr

print(array_of_ones(3))
