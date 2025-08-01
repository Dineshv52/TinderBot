import time

class RateLimiter:
    def __init__(self, max_requests, period_seconds):
        self.max_requests = max_requests
        self.period_seconds = period_seconds
        self.requests = {}

    def is_allowed(self, user_id):
        current_time = time.time()
        if user_id not in self.requests:
            self.requests[user_id] = []

        # Remove requests outside the current period
        self.requests[user_id] = [
            req_time for req_time in self.requests[user_id]
            if current_time - req_time < self.period_seconds
        ]

        if len(self.requests[user_id]) < self.max_requests:
            self.requests[user_id].append(current_time)
            return True
        return False
