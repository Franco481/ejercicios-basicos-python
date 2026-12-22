# Pide la edad de la persona y cuántos boletos quiere. Si tiene menos de 12 años, cada boleto cuesta
# $50; de 12 a 59 años, $80; y de 60 años en adelante, $40. Si compra 5 boletos o más, descuenta 
# 10% del total.
# Muestra el precio por boleto y el total a pagar.

# ENTRADA

ingreso_edad = int(input(("Ingresa su edad: ")))
ingreso_boletos = int(input("Ingrese los boletos que desea comprar: "))

# PROCESO


# PRECIO BOLETOS POR LA EDAD

if ingreso_edad < 12:
    precio_boleto = 50
elif ingreso_edad >= 12 and ingreso_edad <= 59:
    precio_boleto = 80
else:
    precio_boleto = 40

# PRECIO BOLETOS POR LA CANTIDAD DE BOLETOS

if ingreso_boletos >= 5:
    total_a_pagar = (precio_boleto * ingreso_boletos) * 0.9
else:
    total_a_pagar = precio_boleto * ingreso_boletos

# SALIDA
print(f"El precio por boleto es de $ {precio_boleto:.2f}")
print(f"El total a pagar es de $ {total_a_pagar:.2f}")