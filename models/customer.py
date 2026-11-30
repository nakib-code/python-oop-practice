
class Customer:
    def __init__(self, customer_id, name, email, phone):
        self.customer_id = customer_id
        self.name = name
        self._phone = phone
        self.__email = email

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.__email = new_email
        else:
            print("Invalid email address!")

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, new_phone):
        if len(new_phone) >= 10:
            self._phone = new_phone
        else:
            print("Invalid phone number!")

    def display_customer_info(self):
        print(f"Customer ID: {self.customer_id}")
        print(f"Name: {self.name}")
        print(f"Email: {self.__email}")
        print(f"Phone: {self._phone}")
