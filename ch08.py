def main():
    print("hello world1234")

def ex1():
    a = [1, 2, 3, 4, 5]
    b = [1, 2, 3, 4, 5]
    print(a[0], a[1], a[2], a[3], a[4])
    print(b[0], b[1], b[2], b[3], b[4])

def ex2():
    a = [1, 2, 3, 4, 5]
    print(a[0], a[1], a[2], a[3], a[4])

def ex3():
    name = "홍길동"
    age = 32
    s = f"{name}의 나이는 {age}입니다"
    print(s)

if __name__ == "__main__":
    # main()   # 필요시 주석 해제
    ex1()
    ex2()
    ex3()
