import random

YN = ''
while YN not in ('Y', 'y', 'N', 'n'):
  print("Do you want to Sort?\n")
  YN = input("Please enter Y or N.\n\n")

# 1부터 45까지에서 서로 다른 번호 7개(당첨 번호 6개와 보너스 번호 1개)를 뽑는다
Lotto = random.sample(range(1, 46), 7)

if YN in ('Y', 'y') :
  Lotto.sort()

for num in Lotto :
  print(num)
