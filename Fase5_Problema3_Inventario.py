# Nombre del estudiante: Morgan Manuel Horta Pizarro
# Grupo: 213022A_2204
# Programa: Ingeniería Electrónica
# Código fuente: autoría propia

inventario = [[11, "DIODOS", 0, 65],
              [12, "MOSFET", 0, 48],
              [13, "IRF", 0, 21],
              [14, "CAPACITORES", 0, 53],
              [15, "RESISTENCIAS", 0, 36]]

def reabastecimiento(stock, stock_minimo):
    if stock< stock_minimo:
        return (stock_minimo-stock)
    return 0

for componente in inventario:
    while True:
        try:
            componente[2] = int(input(f"ingrese el stock actual {componente[1]}: "))
            if componente[2] < 0:
                print("no puede ingresar una cantidad negativa, intente nuevamente")
            else:
             break
        except ValueError:
            print("Solo numeros enteros, intente nuevamente")
print("\n-----------------------------------------------------------------------")
print("inventario de componentes electrónicos".center(65))
print("-----------------------------------------------------------------------")
print(f"{'CÓDIGO':^8} | {'ARTÍCULO':^15} | {'STOCK':^8} | {'STOCK MINIMO':^14} | {'REABASTECER':^12}")
print("-----------------------------------------------------------------------")
for codigo, articulo, stock, stock_minimo in inventario:
    reabastecer = reabastecimiento(stock, stock_minimo)
    print(f"{codigo:^8} | {articulo:^15} | {stock:^9}| {stock_minimo:^14} | {reabastecer:^12}")
print("-----------------------------------------------------------------------")