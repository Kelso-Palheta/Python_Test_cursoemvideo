n1 = int(input('Digite um valor:'))
n2 = int(input('Digite outro valor:'))
s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
e = n1 ** n2
di = n1 // n2
r = n1 % n2
print('O valor da soma é {}; \nSubtração é {}; \nProduto é {}; \nDivisão é {:.0f}; \nExponenciação é {}; \nDivisão inteira é {}; \nResto da divisão {}'.format(s, sub, m, d, e, di, r))
