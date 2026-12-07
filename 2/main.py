


def main():
    red = {'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5, 'r': 6}
    orange = {'o': 6, 'y': 1, 'g': 2, 'b': 3, 'v': 4, 'r': 5}
    yellow = {'o': 5, 'y': 6, 'g': 1, 'b': 2, 'v': 3, 'r': 4}
    green = {'o': 4, 'y': 5, 'g': 6, 'b': 1, 'v': 2, 'r': 3}
    blue = {'o': 3, 'y': 4, 'g': 5, 'b': 6, 'v': 1, 'r': 2}
    violet = {'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6, 'r': 1}

    with open("actual.txt") as f:
        x = f.readline().strip()

    res = 0
    start = 'r'

    for iter in x:
        match start:
            case 'r':
                res+=red[iter]
            case 'o':
                res+=orange[iter]
            case 'y':
                res+=yellow[iter]
            case 'g':
                res+=green[iter]
            case 'b':
                res+=blue[iter]
            case 'v':
                res+=violet[iter]
        start = iter

    print(res)
            


if __name__ == "__main__":
    main()
