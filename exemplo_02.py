qtd_vendida = 20
valor = 15

total = qtd_vendida * valor
desconto = total * 0.12
vl_pagar = total - desconto

print('\n#### DETALHES DA VENDA ####')
print(30*'/')
print(f'Valor da venda: R$ {total}')
print(f'Desconto: R$ {desconto}')
print(f'Pagamento: R$ {vl_pagar}')
