class Bus:
    def __init__(self, number, route, total_seats):
        self.number =number
        self.route =route
        self.total_seats =total_seats
        self.booked_seats = 0

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def book_seat(self):
        if self.available_seats() > 0:
            self.booked_seats += 1
            return True
        return False
        
class Passenger:

    def __init__(self, name, phone, bus):
        self.name = name
        self.phone = phone
        self.bus = bus

class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):
        if self.username == username and self.password == password:
            return True
        return False


class BusSystem:
    def __init__(self):
        self.buses = []
        self.passengers = []

    def add_bus(self, number, route, seats):
        bus = Bus(number, route, seats)
        self.buses.append(bus)
        print("Bus added successfully!")

    def book_ticket(self, bus_number, name, phone):
        for bus in self.buses:
            if bus.number == bus_number:

                if bus.book_seat():
                    passenger = Passenger(name, phone, bus)
                    self.passengers.append(passenger)

                    print("\nTicket booked successfully!")
                    print(f"Passenger: {name}")
                    print(f"Bus: {bus.number}")
                    print(f"Route: {bus.route}")
                    print("Fare: Tk 500")
                    print(f"Available Seats: {bus.available_seats()}")

                    return

                else:
                    print("Sorry! No seat available.")
                    return
        print('Bus not found')

    def show_buses(self):
        if len(self.buses) == 0:
            print("No buses available.")
            return

        print("\n===== Available Buses =====")

        for bus in self.buses:
            print(
                f"Bus Number: {bus.number} | "
                f"Route: {bus.route} | "
                f"Available Seats: {bus.available_seats()}"
            )


# -------------------------
# Create Objects
# -------------------------

bus_system = BusSystem()

admin = Admin("admin", "1234")

# -------------------------
# Main Menu
# -------------------------

while True:

    print("\n===== BUS TICKET SYSTEM =====")
    print("1. Admin Login")
    print("2. Book Ticket")
    print("3. View Buses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    # -------------------------
    # Admin Login
    # -------------------------

    if choice == "1":

        username = input("Enter username: ")
        password = input("Enter password: ")

        if admin.login(username, password):

            print("\nLogin successful!")

            # Admin Menu
            while True:

                print("\n===== ADMIN MENU =====")
                print("1. Add Bus")
                print("2. View All Buses")
                print("3. Logout")

                admin_choice = input("Enter your choice: ")

                if admin_choice == "1":

                    number = input("Enter bus number: ")
                    route = input("Enter route: ")

                    try:
                        seats = int(input("Enter total seats: "))

                        if seats <= 0:
                            print("Seats must be greater than 0.")
                        else:
                            bus_system.add_bus(number, route, seats)

                    except ValueError:
                        print("Please enter a valid number.")

                elif admin_choice == "2":

                    bus_system.show_buses()

                elif admin_choice == "3":

                    print("Logged out successfully!")
                    break

                else:
                    print("Invalid choice!")

        else:
            print("Wrong username or password!")

    # -------------------------
    # Book Ticket
    # -------------------------

    elif choice == "2":

        if len(bus_system.buses) == 0:
            print("No buses available.")
            continue

        bus_system.show_buses()

        bus_number = input("\nEnter bus number: ")
        name = input("Enter passenger name: ")
        phone = input("Enter phone number: ")

        bus_system.book_ticket(bus_number, name, phone)

    # -------------------------
    # View Buses
    # -------------------------

    elif choice == "3":

        bus_system.show_buses()

    # -------------------------
    # Exit
    # -------------------------

    elif choice == "4":

        print("Thank you for using Bus Ticket System!")
        break

    else:

        print("Invalid choice! Please try again.")





