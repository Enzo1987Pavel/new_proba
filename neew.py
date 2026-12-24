a = float(input("Введите координату A: "))
b = float(input("Введите координату B: "))
c = float(input("Введите координату C: "))
d = float(input("Введите координату D: "))

l1, r1 = min(a, b), max(a, b)
l2, r2 = min(c, d), max(c, d)

left = max(l1, l2)
right = min(r1, r2)

if left < right:
    print("Отрезки пересекаются")
    print(f"Длина отрезка пересечения: {right - left:.3f}".rstrip("0").rstrip("."))
elif left == right:
    print("Отрезки пересекаются в одной точке")
    print("Длина отрезка пересечения: 0")
else:
    print("Отрезки не пересекаются")

