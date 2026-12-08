class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        f = [0] * (n + 1)

        for first, last, seats in bookings:
            f[first - 1] += seats
            f[last] -= seats

        for i in range(1, n):
            f[i] += f[i - 1]

        return f[:n]