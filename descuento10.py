def calcular_descuento(monto_total, porcentaje_descuento=10):
    descuento = monto_total * (porcentaje_descuento / 100)
    return descuento

monto1 = float(input("Ingrese el monto de la primera compra: "))
descuento1 = calcular_descuento(monto1)
total1 = monto1 - descuento1

print("\nPrimera compra:")
print(f"Monto total: ${monto1:.2f}")
print(f"Descuento aplicado (10%): ${descuento1:.2f}")
print(f"Monto final a pagar: ${total1:.2f}")

monto2 = float(input("\nIngrese el monto de la segunda compra: "))
porcentaje2 = float(input("Ingrese el porcentaje de descuento: "))
descuento2 = calcular_descuento(monto2, porcentaje2)
total2 = monto2 - descuento2

print("\nSegunda compra:")
print(f"Monto total: ${monto2:.2f}")
print(f"Descuento aplicado ({porcentaje2}%): ${descuento2:.2f}")
print(f"Monto final a pagar: ${total2:.2f}")
