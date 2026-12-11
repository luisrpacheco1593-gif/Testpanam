nombre = "Ana"
edad = 24
calificaciones = [88, 95, 79]

promedio = sum(calificaciones) / len(calificaciones)

if promedio >= 80:
    print(f"{nombre} aprobó con {promedio:.1f}")
else:
    print(f"{nombre} necesita mejorar: {promedio:.1f}")
