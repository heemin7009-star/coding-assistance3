def ex3():
    rec="홍길동,100,95,98"
    item=rec.split(",")
    print(item)
if __name__ == "__main__":
    ex3()

def ex1():
    name="홍길동"
    age=32
    s=f"{name}의 나이는 {age}입니다"
    print(s)

if __name__ == "__main__":
    ex1()          

class Stock:
    종목코드 = None
    회사명 = None
    현재가 = None
    거래량 = None
    예측 = None

    def evaluate(self):
        ret = f"종목코드:{self.종목코드}, 회사명:{self.회사명}, 현재가:{self.현재가}, 거래량:{self.거래량}, 예측:{self.예측}"
        print(ret)


def ex6():
    a = 5
    b = "hello"

    c = Stock()
    c.종목코드 = "005930"
    c.회사명 = "삼성전자"
    c.현재가 = 70000
    c.거래량 = 10000000
    c.예측 = 1

    d = Stock()
    d.종목코드 = "000660"
    d.회사명 = "SK하이닉스"
    d.현재가 = 150000
    d.거래량 = 10000000
    d.예측 = 0

    c.evaluate()
    d.evaluate()


if __name__ == "__main__":
    ex6()
