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
        self._delivery_fee = 0
        self.delivery_fee = delivery_fee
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

    @delivery_fee.setter
    def delivery_fee(self, value):
        if value > 0:
            self._delivery_fee = value
        else:
            raise ValueError("Delivery Fee must be greater than zero")

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if value is not None and value.get_full_address().strip() != "":
            self._destination = value
        else:
            raise ValueError("Destination cannot be empty")

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee
        else:
            raise ValueError("Delivery Fee must be greater than zero")

    def _print_common(self):
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight, "KG")
        print("Delivery Fee:", self.delivery_fee, "EGP")

    def print_shipment(self):
        print("\nStandard Shipment")
        self._print_common()
        print("Estimated Cost:", self.estimated_cost, "EGP")


# Standard Shipment

class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)


# Express Shipment

class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, destination)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value >= 0:
            self._extra_fee = value
        else:
            raise ValueError("Extra Fee must be zero or greater")

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self):
        print("\nExpress Shipment")
        self._print_common()
        print("Extra Fee:", self.extra_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")


# International Shipment

class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, destination_country, customs_fee):

        super().__init__(tracking_code, description, weight, delivery_fee, destination)

        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if value.strip() != "":
            self._destination_country = value
        else:
            raise ValueError("Destination Country cannot be empty")

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value >= 0:
            self._customs_fee = value
        else:
            raise ValueError("Customs Fee must be zero or greater")

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self):
        print("\nInternational Shipment")
        self._print_common()
        print("Destination Country:", self.destination_country)
        print("Customs Fee:", self.customs_fee, "EGP")
        print("Estimated Cost:", self.estimated_cost, "EGP")


# Delivery Center

class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = [None] * 20

    def __getitem__(self, index):
        if 0 <= index < 20:
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < 20:
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False

    def remove_shipment(self, tracking_code):
        for i in range(20):
            shipment = self.__shipments[i]

            if shipment is not None:
                if shipment.tracking_code == tracking_code:
                    self.__shipments[i] = None
                    return True

        return False

    def print_all_shipments(self):
        print("\n================================")
        print("Delivery Center:", self.center_name)
        print("================================")

        for i in range(20):
            if self.__shipments[i] is not None:
                self.__shipments[i].print_shipment()
                print("--------------------------------")


# Main

def main():

    print("SMART DELIVERY MANAGEMENT SYSTEM")
    print("--------------------------------")

    center_name = input("Enter Delivery Center Name: ")
    center = DeliveryCenter(center_name)

    # Standard Shipment

    print("\nEnter Standard Shipment")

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
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero.")
        delivery_fee = float(input("Delivery Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment1 = StandardShipment(
        tracking_code, description, weight, delivery_fee, address
    )

    center.add_shipment(shipment1)
    print("Shipment Added Successfully.")


    # Express Shipment

    print("\nEnter Express Shipment")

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
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero.")
        delivery_fee = float(input("Delivery Fee: "))

    extra_fee = float(input("Extra Fee: "))
    while extra_fee < 0:
        print("Extra Fee cannot be negative.")
        extra_fee = float(input("Extra Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment2 = ExpressShipment(
        tracking_code, description, weight, delivery_fee, address, extra_fee
    )

    center.add_shipment(shipment2)
    print("Shipment Added Successfully.")


    # International Shipment

    print("\nEnter International Shipment")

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
    while delivery_fee <= 0:
        print("Delivery Fee must be greater than zero.")
        delivery_fee = float(input("Delivery Fee: "))

    destination_country = input("Destination Country: ")
    while destination_country.strip() == "":
        print("Destination Country cannot be empty.")
        destination_country = input("Destination Country: ")

    customs_fee = float(input("Customs Fee: "))
    while customs_fee < 0:
        print("Customs Fee cannot be negative.")
        customs_fee = float(input("Customs Fee: "))

    city = input("City: ")
    street = input("Street: ")
    building_number = int(input("Building Number: "))

    address = DeliveryAddress(city, street, building_number)

    shipment3 = InternationalShipment(
        tracking_code, description, weight, delivery_fee,
        address, destination_country, customs_fee
    )

    center.add_shipment(shipment3)
    print("Shipment Added Successfully.")


    # Print All Shipments

    center.print_all_shipments()


    # Search for Shipment

    search_code = input("\nEnter Tracking Code to Search: ")

    found = False

    for i in range(20):
        shipment = center[i]

        if shipment is not None:
            if shipment.tracking_code == search_code:
                print("\nShipment Found:")
                shipment.print_shipment()
                found = True
                break

    if not found:
        print("Shipment Not Found.")


    # Remove Shipment

    remove_code = input("\nEnter Tracking Code to Remove: ")

    if center.remove_shipment(remove_code):
        print("Shipment Removed Successfully.")
    else:
        print("Shipment Not Found.")


    # Print Remaining Shipments

    print("\nRemaining Shipments:")
    center.print_all_shipments()


if __name__ == "__main__":
