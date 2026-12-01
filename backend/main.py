
# ==========================================
# 파이썬 초보자를 위한 계산기 프로그램
# 파일명 : main.py
# ==========================================


# 1. 계산 함수 정의

def add(a, b):
    """덧셈"""
    return a + b


def subtract(a, b):
    """뺄셈"""
    return a - b


def multiply(a, b):
    """곱셈"""
    return a * b


def divide(a, b):
    """나눗셈"""
    if b == 0:
        return None
    return a / b


def remainder(a, b):
    """나머지 계산"""
    if b == 0:
        return None
    return a % b


# 2. 계산기 메인 프로그램

def calculator():

    print("=" * 35)
    print("       파이썬 초보자 계산기")
    print("=" * 35)

    while True:

        # 메뉴 출력
        print("\n[ 계산 메뉴 ]")
        print("1. 덧셈 (+)")
        print("2. 뺄셈 (-)")
        print("3. 곱셈 (*)")
        print("4. 나눗셈 (/)")
        print("5. 나머지 (%)")
        print("0. 프로그램 종료")

        # 연산 선택
        choice = input("\n원하는 연산을 선택하세요: ")

        # 종료 기능
        if choice == "0":
            print("\n계산기를 종료합니다.")
            print("이용해 주셔서 감사합니다!")
            break

        # 잘못된 메뉴 선택 확인
        if choice not in ["1", "2", "3", "4", "5"]:
            print("잘못된 선택입니다. 다시 입력하세요.")
            continue

        # 숫자 입력
        try:
            num1 = float(input("첫 번째 숫자 입력: "))
            num2 = float(input("두 번째 숫자 입력: "))

        except ValueError:
            print("숫자만 입력할 수 있습니다.")
            continue

        # 연산 실행
        if choice == "1":
            result = add(num1, num2)
            operator = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            operator = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            operator = "*"

        elif choice == "4":
            result = divide(num1, num2)
            operator = "/"

        elif choice == "5":
            result = remainder(num1, num2)
            operator = "%"

        # 0으로 나누는 경우 확인
        if result is None:
            print("오류: 0으로 나눌 수 없습니다.")
            continue

        # 계산 결과 출력
        print("\n" + "=" * 35)
        print(f"계산식: {num1} {operator} {num2}")
        print(f"계산 결과: {result:g}")
        print("=" * 35)


# 3. 프로그램 시작점

if __name__ == "__main__":
    calculator()
