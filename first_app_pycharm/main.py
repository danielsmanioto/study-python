# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def draw_linha(caract) :
    str = ''
    for i in range(0, 10):
        str += caract
    print(str)

def draw_coluna(caract) :
    for i in range(0, 10) :
        print(caract)

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.

    nome = 'daniel smanioto'
    print(f'Hi, {nome}')

    if(nome == name ) :
        print("nomes são iguais")
    else :
        print('nomes diferentes')

    draw_linha('-')
    draw_coluna('|')

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('dani')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
