from collections import deque

enemies = deque(["Slime", "Slime", "Zombie", "Dragon"])
while enemies:
    current = enemies.popleft()
    print(f"Б'ємо: {current}!")
# Б'ємо: Slime!
# Б'ємо: Slime!
# Б'ємо: Zombie!
# Б'ємо: Dragon!