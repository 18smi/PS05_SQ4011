def main():
    ...


def shorten(word):
    output_string = ""
    for i in word:
        if i.lower() != 'a' and i.lower() != 'e' and i.lower() != 'i' and i.lower() != 'o' and i.lower() != 'u':
            output_string += i
    return output_string


if __name__ == "__main__":
    main()