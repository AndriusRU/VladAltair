def fib(count: int):
    if count > 1:
        l = [0, 1]
        while len(l) < count:
            l.append(l[len(l)-1]+l[len(l)-2])
        return l
    elif count == 1:
        return [0]
    else:
        return []


if __name__ == '__main__':
    a, b = map(int, input().split())
    n = 1
    while max(fib(n)) <= b:
        n+=1

    n-=1
    l = fib(n)

    while len(l) > 0 and l[0] < a :
        l.pop(0)

    if len(l) > 0:
        print(*l)
    else:
        print("В заданном диапозоне нет чисел Фибоначчи")
