class Dental_Appointment:
    def __init__(self, customer, time, date, type):
        self.customer = "Kurt Ian"
        self.time = "10:00 AM"
        self.date = "2024-06-15"
        self.type = "preventive"

    def appntchk(self):
        if self.time >= "12:00 PM" and self.time <= "1:00 PM":
            return "Lunch break, appointment cannot be scheduled."
        if self.type not in ["preventive", "restorative", "cosmetic", "orthodontic", "surgical care"]:
            return "Invalid appointment type."
        else:
            return "Appointment scheduled successfully."

    def __str__(self):
        return f"Appointment for {self.customer} on {self.date} at {self.time} for {self.type}."

    