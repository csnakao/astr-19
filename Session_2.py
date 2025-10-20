# This function prints the sum, difference, and multiplys two
# numbers a and b

def operations(a, b):
    sum = float(a + b)
    print(sum, type(sum))
    diff = int(a - b)
    print(diff, type(diff))
    multiply = float(a * b)
    print(multiply, type(multiply))
    
def main():
    operations(1, 2.2)

if __name__ == "__main__":
    main()