def f(x):
    return x**3 + 8

def main():
    f_x = (f(9))
    print(f_x)
    if f_x > 27:
        print("YAY!")


if __name__ == '__main__':
    main()