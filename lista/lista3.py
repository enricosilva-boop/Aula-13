'''3. Remoção de Itens (remove e pop)
Enunciado: Crie uma lista de compras contendo ["arroz", "feijão", "carne", "legumes", "alface"].
Remova o item "carne" utilizando o método remove().
Utilize o método pop() para remover e salvar em uma variável o último item da lista ("alface").
Exiba a lista modificada e o item que foi removido pelo pop().
'''

compras = ['arroz', 'feijão', 'carne', 'legumes', 'alface']

compras.remove('carne') 
item_removido = compras.pop(2)

print('Lista atual: ', compras)
print('Item removido: ', item_removido)
