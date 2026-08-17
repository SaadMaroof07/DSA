class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def middleNode(head: ListNode) -> ListNode:
    slow = head
    fast = head

    # Check karte raho ke fast aur fast.next None na ho
    while fast and fast.next:
        slow = slow.next        # 1 step[cite: 1]
        fast = fast.next.next   # 2 steps[cite: 1]

    return slow  # Slow is now at the middle![cite: 1, 2]