# Smart Parking Allocation System Using Greedy Algorithm

class SmartParkingSystem:
    def __init__(self, total_slots):
        # Create parking slots
        self.available_slots = list(range(1, total_slots + 1))
        self.occupied_slots = []

    def allocate_slot(self):
        # Greedy Algorithm:
        # Always allocate the nearest available slot
        if not self.available_slots:
            print("No parking slots available!")
            return

        slot = self.available_slots.pop(0)
        self.occupied_slots.append(slot)

        print(f"Parking Slot Allocated: {slot}")

    def release_slot(self, slot):
        # Free an occupied slot
        if slot in self.occupied_slots:
            self.occupied_slots.remove(slot)
            self.available_slots.append(slot)
            self.available_slots.sort()
            print(f"Parking Slot {slot} Released Successfully.")
        else:
            print("Invalid Slot Number!")

    def display_status(self):
        print("\n===== PARKING STATUS =====")
        print("Available Slots:", self.available_slots)
        print("Occupied Slots :", self.occupied_slots)
        print("==========================\n")


def main():
    print("======================================")
    print(" SMART PARKING ALLOCATION SYSTEM ")
    print(" USING GREEDY ALGORITHM")
    print("======================================")

    total_slots = int(input("Enter Total Parking Slots: "))
    parking = SmartParkingSystem(total_slots)

    while True:
        print("\n1. Park Vehicle")
        print("2. Release Slot")
        print("3. Display Parking Status")
        print("4. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            parking.allocate_slot()

        elif choice == "2":
            slot = int(input("Enter Slot Number to Release: "))
            parking.release_slot(slot)

        elif choice == "3":
            parking.display_status()

        elif choice == "4":
            print("Thank You for Using Smart Parking System!")
            break

        else:
            print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()