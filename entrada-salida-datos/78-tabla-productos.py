p1, c1, pr1 = "Cuaderno", 3, 12.5
p2, c2, pr2 = "Lapicero", 10, 2.25
p3, c3, pr3 = "Mochila", 1, 185.0

print(f"{'Producto':<12}{'Cant':>6}{'Precio':>10}{'Subtotal':>11}")
print("-"*39)
print(f"{p1:<12}{c1:>6}{pr1:>10.2f}{c1 * pr1:>11.2f}")
print(f"{p2:<12}{c2:>6}{pr2:>10.2f}{c2 * pr2:>11.2f}")
print(f"{p3:<12}{c3:>6}{pr3:>10.2f}{c3 * pr3:>11.2f}")
print("-"*39)
total = c1 * pr1 + c2 * pr2 + c3 * pr3
print(f"{'TOTAL':<28}{total:>11.2f}")