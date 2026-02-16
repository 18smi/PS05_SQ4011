
def main():
    ...


def convert(fraction):
    numerator = 0
    denominator = 0

    invalid_input = True
    while invalid_input:
        pos = 0
        while fraction[pos] != '/':
            numerator = numerator*10 + int(fraction[pos])
            pos += 1
        pos += 1
        while fraction[pos] != '\0':
            denominator = denominator*10 + int(fraction[pos])
            pos += 1

        if denominator != 0 and numerator <= denominator:
            invalid_input = False

    return (numerator * 100) / denominator


def gauge(percentage):
    if persentage_f <= 1:
        print('E')
    elif persentage_f >= 99:
        print('F')
    elif persentage_f % 1 < 0.5:
        print(int(persentage_f), '%', sep='')
    else:
        print(int(persentage_f) + 1, '%', sep='')


if __name__ == "__main__":
    main()







