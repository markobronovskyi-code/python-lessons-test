stack = []
stack.append("Намалювати коло")
stack.append("Рух гравця")
stack.append("Стріляти")
print(stack[-1])          # Стріляти (остання дія)

undone = stack.pop()     # Забрали: Стріляти
print(stack[-1])          # Рух гравця (тепер остання)