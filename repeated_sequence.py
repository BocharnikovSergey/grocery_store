def build_sequence_1(n: int) -> str:
    """
    Возвращает первые n элементов последовательности
    12233344444...
    Сначала определяет последний символ последовательности,
    потом строит последовательность и обрезает результат до n.
    Сложность по времени O(n)
    Сложность по памяти O(n).
    """
    left, right = 1, n
    while left < right:
        middle = (left + right) // 2
        if middle * (middle + 1) // 2 >= n:
            right = middle
        else:
            left = middle + 1
    result = []
    for num in range(1, left + 1):
        result.extend(str(num) * num)
    return ''.join(result[:n])


def build_sequence_2(n: int) -> None:
    """
    Последовательно выводит первые n элементов последовательности
    12233344444...
    Сложность по временни O(n)
    Сложность по памяти O(1).
    """
    num = 1
    count = 0
    while count < n:
        for _ in range(num):
            if count == n:
                break
            print(num, end='')
            count += 1
        num += 1


if __name__ == '__main__':
    print(build_sequence_1(5))
