n1 = int(input('Digite um valor:'))
n2 = int(input('Digite outro valor:'))
s = n1 + n2
sub = n1 - n2
m = n1 * n2
d = n1 / n2
e = n1 ** n2
di = n1 // n2
r = n1 % n2
print('O valor da soma é {}, da subtração é {}, do produto é {} e da divisão é {:.2f}'.format(s, sub, m, d), end='. ')
print('O valor da potenciação é {}, da divisão inteira é {} e do resto da divisão é {}'.format(e, di, r), '.')
