from rich import inspect
from funcionarios import *

def main():
    f1 = FuncionarioHorista("José da silva", valor_hora=12, qtd_horas=190)
    inspect(f1)
    f1.calcular_salario()
    f1.analisar_salario()

    f2 = FuncionarioMensalista("José pereira", 1800)
    inspect(f2)
    f2.calcular_salario()
    f2.analisar_salario()
    
if __name__ == '__main__':
    main()



