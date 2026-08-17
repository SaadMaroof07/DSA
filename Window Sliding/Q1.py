# Fruits into Baskets Code (Python)
# Python
def total_fruit(fruits):
    start = 0
    max_length = 0
    baskets = {}  # Yeh hamari baskets hain (HashMap)

    # 'end' pointer aage barhta jayega
    for end in range(len(fruits)):
        current_fruit = fruits[end]
        
        # 1. Fruit ko basket me dalo ya us ka count barhao
        if current_fruit in baskets:
            baskets[current_fruit] += 1
        else:
            baskets[current_fruit] = 1

        # 2. Agar baskets me fruits ki QISMEIN (types) 2 se zyada ho jayein
        while len(baskets) > 2:
            left_fruit = fruits[start]
            baskets[left_fruit] -= 1  # Shuru wale fruit ka count 1 kam karo
            
            # Agar wo fruit bilkul khatam ho jaye, tu basket se nikal do
            if baskets[left_fruit] == 0:
                del baskets[left_fruit]
                
            start += 1  # Window ko left se chota karo (Slide)

        # 3. Har step par window ka size calculate karo aur sab se bara size save karo
        current_window_size = end - start + 1
        max_length = max(max_length, current_window_size)

    return max_length

# --- Aap ki di hui Example par Test karte hain ---
my_fruits = ['mango', 'peach', 'mango', 'banana']
print("Maximum fruits we can collect:", total_fruit(my_fruits))