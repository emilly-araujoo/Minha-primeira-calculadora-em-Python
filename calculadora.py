def somar(n1, n2):
    return n1 + n2


while True:
    print("""
      
╔══════════════════════════════╗
║       🧮 CALCULADORA         ║
╠══════════════════════════════╣
║  + - Adição                  ║
║  - - Subtração               ║
║  * - Multiplicação           ║
║  / - Divisão                 ║
║  5 - Sair                    ║
╚══════════════════════════════╝
""")
    
    op = input('Escolha a operação desejada: ')
    
    if op == '5':
        print('Encerrando...')
        break
    
    if op not in ['+', '-', '*', '/']:
        print('Operação inválida!')
        input('Pressione ENTER para continuar ')
        continue

    n1 = float(input('Escreva o primeiro numero: '))
    n2 = float(input('Escreva o segundo numero: '))

    if op == '+':
        resultado = somar(n1,n2)
        print(f'O resultado da operação é {resultado}')
    elif op == '-':
        resultado = n1 - n2
        print(f'O resultado da operacão é {resultado}')
    elif op == '*':
        resultado = n1 * n2
        print(f'O resultado da operação é {resultado}')
    elif op == '/':
        if n2 == 0:
            print('Não se divide por 0!')
        else:
            resultado = n1 / n2
            print(f'O resultado da operação é {resultado}')