a = float(input("a를 입력하시오: "))
b = float(input("b를 입력하시오: "))
c = float(input("c를 입력하시오: "))

r = b ** 2 -4 * a * c

if (a == 0):
    print("a가 0이면 이차방정식이 아닙니다.")

elif (r > 0):
    x = (-b -((b ** 2 - 4 * a * c) ** 0.5)) / (2*a)
    y = (-b +((b ** 2 - 4 * a * c) ** 0.5)) / (2*a)
    print("실근은 %lf와 %lf입니다." %(x, y))

elif (r == 0):
    x = -b / (2 * a) + 0  # b가 0일 때 -0이 되지 않게 0을 더한다
    print("중근은 %lf입니다." %x)
else:
    print("실근은 존재하지 않습니다.")
