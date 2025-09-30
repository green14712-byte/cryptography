def print_multiplication_table():
  cell_width = 5
  separator_line = '-' * ((cell_width + 1) * 10 -1)

  #해더행 출력
  print(separator_line)
  print(f'{"x":^{cell_width}}', end = ' ')
  for i in range(1,10): 
    print(f'{i:^{cell_width}}', end = ' ')
  print()
  print(separator_line)

#테이블부분
  for i in range(1,10):
    print(f'{i:^{cell_width}}', end=' ')
    for j in range(1, 10):
      print(f'{i * j:^{cell_width}}', end=' ')
    print()

#하단구분선
  print(separator_line)

#함수호출
print_multiplication_table()