welcome = input('Vamos descobrir quanto você tem em dólares. Aperte enter para continuar')
while True:
    try:
        valor = float(input('Quantos reais você tem: '))
        break
    except ValueError:
        print('Digite apenas números!')
us = 5.41
r = print(f'Com R${valor:.2f} reais, você tem um total de U${valor/us:.2f} dólares.')
