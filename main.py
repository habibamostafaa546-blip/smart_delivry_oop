import copy


# Classes

class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return self.city + ", " + self.street + ", Building " + str(self.building_number)


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = delivery_fee
        self.destination = destination

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if value.strip() != "":
            self._description = value
        else:
            raise ValueError("Description cannot be empty")

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self._weight = value
        else:
            raise ValueError("Weight must be greater than zero")

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        self._destination = value

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print("\nTracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight)
        print("Delivery Fee:", self.delivery_fee)
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost)


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False


# Main

def main():
    center = DeliveryCenter()

    print("SMART DELIVERY MANAGEMENT SYSTEM")
    print("--------------------------------")

    for i in range(3):
        print("\nEnter Shipment", i + 1)

        tracking_code = input("Tracking Code: ")

        description = input("Description: ")
        while description.strip() == "":
            print("Description cannot be empty.")
            description = input("Description: ")

        weight = float(input("Weight: "))
        while weight <= 0:
            print("Weight must be greater than zero.")
            weight = float(input("Weight: "))

        delivery_fee = float(input("Delivery Fee: "))

        city = input("City: ")
        street = input("Street: ")
        building_number = int(input("Building Number: "))

        address = DeliveryAddress(city, street, building_number)

        shipment = Shipment(
            tracking_code,
            description,
            weight,
            delivery_fee,
            address
        )

        if center.add_shipment(shipment):
            print("Shipment added successfully.")

    print("\nALL SHIPMENTS")
    print("-------------")

    for i in range(3):
        if center[i] is not None:
            center[i].print_shipment()

    search_code = input("\nEnter tracking code to search: ")

    found = False

    for i in range(10):
        shipment = center[i]

        if shipment is not None:
            if shipment.tracking_code == search_code:
                print("\nShipment Found:")
                shipment.print_shipment()
                found = True
                break

    if not found:
        print("Shipment not found.")

    print("\nADDRESS COPY DEMONSTRATION")

    address1 = DeliveryAddress("Cairo", "Main Street", 15)
    address2 = copy.copy(address1)

    address2.street = "New Street"

    print("Original Address:", address1.get_full_address())
    print("Copied Address:", address2.get_full_address())


if __name__ == "__main__":
    main()
    
