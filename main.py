"""Simulasi pemesanan kabin kapal pesiar."""
from dataclasses import dataclass

CABINS = {"interior": 450, "ocean_view": 650, "balcony": 950, "suite": 1800}

@dataclass
class Booking:
    passenger: str
    cabin: str
    nights: int
    guests: int

    def total(self) -> float:
        base = CABINS[self.cabin] * self.nights * self.guests
        port_tax = 35 * self.guests
        discount = 0.10 * base if self.nights >= 7 else 0
        return base + port_tax - discount

if __name__ == "__main__":
    booking = Booking("Alfan", "balcony", nights=7, guests=2)
    print(f"Penumpang : {booking.passenger}")
    print(f"Kabin     : {booking.cabin}")
    print(f"Durasi    : {booking.nights} malam, {booking.guests} tamu")
    print(f"Total     : ${booking.total():,.2f}")
