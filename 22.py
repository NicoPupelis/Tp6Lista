from lista_lista import Lista

class Jedi():
    def __init__(self, nombre, maestros, sables, especie):
        self.nombre = nombre
        self.maestros = maestros
        self.sables = sables
        self.especie = especie

    def __str__(self):
        return f'{self.nombre} - Maestros: {self.maestros} - Sables: {self.sables} - Especie: {self.especie}'

j1 = Jedi('Ahsoka Tano', ['Anakin Skywalker'], ['verde', 'azul'], 'togruta')
j2 = Jedi('Kit Fisto', ['N/A'], ['verde'], 'nautolano')
j3 = Jedi('Luke Skywalker', ['Obi-Wan Kenobi', 'Yoda'], ['verde'], 'humano')
j4 = Jedi('Yoda', [], ['verde'], 'desconocida')
j5 = Jedi('Qui-Gon Jin', ['Count Dooku'], ['verde'], 'humano')
j6 = Jedi('Mace Windu', ['Yoda'], ['violeta'], 'humano')
j7 = Jedi('Aayla Secura', ['Quinlan Vos'], ['azul'], "twi'lek")
j8 = Jedi('Rey', ['Luke Skywalker'], ['amarillo'], 'humano')
j9 = Jedi('Anakin Skywalker', ['Qui-Gon Jin'], ['azul', 'rojo'], 'humano')

lista_jedis = Lista()
for jedi in [j1, j2, j3, j4, j5, j6, j7, j8, j9]:
    lista_jedis.insert(jedi, 'nombre')

print('a)')
lista_jedis.barrido()
print()
lista_jedis.ordenar('especie')
lista_jedis.barrido()
lista_jedis.ordenar('nombre')
print()

print('b)')
for nombre in ['Ahsoka Tano', 'Kit Fisto']:
    pos = lista_jedis.search(nombre, 'nombre')
    if pos is not None:
        print(lista_jedis.get_element_by_index(pos)[0])
print()

print('c)')
for maestro in ['Yoda', 'Luke Skywalker']:
    for i in range(lista_jedis.size()):
        jedi = lista_jedis.get_element_by_index(i)[0]
        if maestro in jedi.maestros:
            print(f'{jedi.nombre} fue aprendiz de {maestro}')
print()

print('d)')
for i in range(lista_jedis.size()):
    jedi = lista_jedis.get_element_by_index(i)[0]
    if jedi.especie in ['humano', "twi'lek"]:
        print(jedi)
print()

print('e)')
for i in range(lista_jedis.size()):
    jedi = lista_jedis.get_element_by_index(i)[0]
    if jedi.nombre.startswith('A'):
        print(jedi)
print()

print('f)')
for i in range(lista_jedis.size()):
    jedi = lista_jedis.get_element_by_index(i)[0]
    if len(jedi.sables) > 1:
        print(jedi)
print()

print('g)')
for i in range(lista_jedis.size()):
    jedi = lista_jedis.get_element_by_index(i)[0]
    if 'amarillo' in jedi.sables or 'violeta' in jedi.sables:
        print(jedi)
print()

print('h)')
for maestro in ['Qui-Gon Jin', 'Mace Windu']:
    for i in range(lista_jedis.size()):
        jedi = lista_jedis.get_element_by_index(i)[0]
        if maestro in jedi.maestros:
            print(f'{jedi.nombre} fue aprendiz de {maestro}')
