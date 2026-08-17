def get_next_square_sum(n: int) -> int:
    """Helper function: Digits ke squares ka sum nikalta hai."""
    total_sum = 0
    while n > 0:
        digit = n % 10          # Aakhri digit nikalo
        total_sum += digit ** 2 # Digit ka square add karo
        n = n // 10             # Aakhri digit hatao
    return total_sum

def isHappy(n: int) -> bool:
    slow = n
    fast = n

    while True:
        slow = get_next_square_sum(slow)                      # 1 step (1 baar sum)
        fast = get_next_square_sum(get_next_square_sum(fast)) # 2 steps (2 baar sum)

        # Agar slow aur fast mil jayein, toh loop ruk jaye
        if slow == fast:
            break

    # Agar meeting point 1 hai, toh Happy Number hai!
    return slow == 1