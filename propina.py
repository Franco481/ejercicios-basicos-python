# Pide el total de la cuenta y el porcentaje de propina. Muestra cuánto 
# es de propina y cuánto se paga en total

# ENTRADA

total_cuenta = float(input("Ingrese el total de la cuenta: "))
porcentaje_propina = float(input("Ingrese el porcentaje de propina (sin el simbolo %): ")) # el float convierte el input a decimal para poder hacer operaciones matemáticas

# PROCESO

propina = total_cuenta * (porcentaje_propina / 100)
total_a_pagar = total_cuenta + propina

# SALIDA

print(f"La propina es de {propina:.2f} y el total a pagar es de $ {total_a_pagar:.2f}")  # .2f para mostrar solo dos decimales