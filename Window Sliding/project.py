import time

class SlidingWindowRateLimiter:
    def __init__(self, window_size_in_seconds, max_requests):
        # Window ka time size (e.g., 5 seconds)
        self.window_size = window_size_in_seconds
        # Aik window me maximum kitni requests allow hain (e.g., 3)
        self.max_requests = max_requests
        # Har user ka record rakhne ke liye aik dictionary (Hash Table)
        self.user_requests = {}

    def allow_request(self, user_ip):
        current_time = time.time()  # 1. Maujuda time nikalna (Seconds me)

        # Agar yeh user naya hai, tu is ki khali list banao
        if user_ip not in self.user_requests:
            self.user_requests[user_ip] = []

        # User ki pichli requests ka record uthayein
        timestamps = self.user_requests[user_ip]

        # --- SLIDING WINDOW LOGIC SHURU ---
        # 2. Window ko slide karo! Jo requests 5 second se purani ho chuki hain, unhein nikal do
        while timestamps and (current_time - timestamps[0] > self.window_size):
            timestamps.pop(0)  # List ke shuru se purani request delete (Slide Window)
        # --- SLIDING WINDOW LOGIC KHATAM ---

        # 3. Check karo ke kya abhi bhi window ke andar requests limit se kam hain?
        if len(timestamps) < self.max_requests:
            timestamps.append(current_time)  # Nayi request ka time shamil karo
            return True   # Request allow kar di
        else:
            return False  # Request block kar di (Rate limit exceed)

# --- PROJECT TEST CODE ---
limiter = SlidingWindowRateLimiter(window_size_in_seconds=5, max_requests=3)
user_ip = "192.168.1.1"

# 4. User lagatar 4 requests bhejta hai
for i in range(1, 5):
    if limiter.allow_request(user_ip):
        print(f"Request {i}: ✅ Request Allowed!")
    else:
        print(f"Request {i}: ❌ Blocked! Too many requests (Rate Limit)!")
    time.sleep(0.5) # Har request ke beech me thoda gap