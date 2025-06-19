#option 1
print(f'Opion 1: {(lambda x,y: x+y)(2,3)}')

#option 2
add = lambda x,y: x+y
print(f'Opion 2: {add(2,3)}')

#example with list (ugly)
price = [3, 6, 2, 4]
price_sq = [(lambda x: x * 2)(x) for x in price]
print(price_sq)

# easy to read
price_sq = map(lambda x: x * 2, price)
print(list(price_sq))