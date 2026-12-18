from datetime import datetime

class DentalAppointment:

    def __init__(self, customer, time, date, appointment_type):
        self.customer = customer
        self.time = time
        self.date = date
        self.appointment_type = appointment_type

    def appntchk(self):

        valid_types = [
            "preventive",
            "restorative",
            "cosmetic",
            "orthodontic",
            "surgical care"
        ]

        # Validate appointment type
        if self.appointment_type not in valid_types:
            return "Invalid appointment type."

        # Convert string into a time object
        appointment_time = datetime.strptime(
            self.time, "%I:%M %p"
        ).time()

        lunch_start = datetime.strptime("12:00 PM", "%I:%M %p").time()
        lunch_end = datetime.strptime("01:00 PM", "%I:%M %p").time()

        # Validate lunch break
        if lunch_start <= appointment_time <= lunch_end:
            return "Lunch break, appointment cannot be scheduled."

        return "Appointment scheduled successfully."

    def __str__(self):
        return f"Appointment for {self.customer} on {self.date} at {self.time} for {self.appointment_type}."