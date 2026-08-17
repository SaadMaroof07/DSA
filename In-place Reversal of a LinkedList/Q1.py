class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverseKGroup(head: ListNode, k: int) -> ListNode:
    if not head or k == 1:
        return head

    # Dummy node head se pehle attach karte hain connection asan karne ke liye
    dummy = ListNode(0)
    dummy.next = head
    prev_group_end = dummy

    while True:
        # Step 1: Check karo kya k-th node exist karta hai
        kth = get_kth_node(prev_group_end, k)
        if not kth:
            break  # K elements nahi bache, stop kar do
        
        next_group_start = kth.next

        # Step 2: K elements ko reverse karo (Standard In-place logic)
        prev = kth.next
        curr = prev_group_end.next
        
        while curr != next_group_start:
            tmp = curr.next
            curr.next = prev
            prev = curr
            curr = tmp

        # Step 3: Connections adjust karo
        tmp = prev_group_end.next
        prev_group_end.next = kth
        prev_group_end = tmp

    return dummy.next

# Helper Function: Kth node dhoondne ke liye
def get_kth_node(curr, k):
    while curr and k > 0:
        curr = curr.next
        k -= 1
    return curr