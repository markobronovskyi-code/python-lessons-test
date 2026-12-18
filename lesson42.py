def find_item(items, target):
    for index, item in enumerate(items):
        print(f"Looking for {target}. Checked: {item}")

        if item == target:
            print(f"Found {target} at index {index}")
            return index

    print(f"{target} was not found")
    return -1


items = ["sword", "shield", "potion"]
find_item(items, "shield")