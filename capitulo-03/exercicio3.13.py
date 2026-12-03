# Exercício 3.13) Escreva um programa que converta uma temperatura digitada em °C em °F.
# A fórmula para essa conversão é: F = 9.C / 5 + 32

C = float(input("°C: "))
F = 9 * C / 5 + 32

print(f"temperatura de °{C:.1f} para °{F:.1f}")
