preço = float(input('O produto custa R$: '))
desconto = preço * 10 / 100
promoção = preço - desconto
print('O produto com desconto de 10% passa a custar R$ {}'.format(promoção))