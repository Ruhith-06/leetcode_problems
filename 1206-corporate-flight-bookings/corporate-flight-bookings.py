class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        f = [0] * (n + 2)

        for first, last, seats in bookings:
            f[first] += seats
            f[last + 1] -= seats

        for i in range(1, n + 1):
            f[i] += f[i - 1]

        return f[1:n + 1]