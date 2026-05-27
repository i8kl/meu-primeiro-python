nome = input('me diga seu nome :')

idade = input('agora sua idade :')
ano = input('seu ano de nacimento :')
print('seu nome e {} e sua idade e {} e o ano que voce nasceu {}'.format( nome , idade , ano ))
n1 = int(input('para voce ter acesso dijite um nomero maior que 10 : '))
n2 = int(input('agora fala o segundo numero :'))
s = n1 + n2

print('{} menos {} da {}'.format( n1 , n2 , s))

if s > 10:
   print('Seja bem-vindo ao Mundo Python!')
elif s == 10:
   print(' Você tirou exatamente 10 na lista! ')
else:
   print(' Você não tirou 10. O resultado precisa ser maior que 10.')
