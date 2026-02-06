6006# Programa para calcular salario neto

salario = float(input("Ingrese el salario base: "))

# Descuentos de ley
isss = salario * 0.03
afp = salario * 0.0725

salario_descuentos = salario - isss - afp

# Cálculo de renta
if salario_descuentos <= 472:
    renta = 0
elif salario_descuentos <= 895.24:
    renta = (salario_descuentos - 472) * 0.10 + 17.67
elif salario_descuentos <= 2038.10:
    renta = (salario_descuentos - 895.24) * 0.20 + 60
else:
    renta = (salario_descuentos - 2038.10) * 0.30 + 288.57

# Salario neto
salario_neto = salario - isss - afp - renta

# Mostrar resultados
print("---------------")
print("ISSS: $", round(isss, 2))
print("AFP: $", round(afp, 2))
print("Renta: $", round(renta, 2))
print("Salario Neto: $", round(salario_neto, 2))
print("---------------")
