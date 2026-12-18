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
        clinic_hours_start = datetime.strptime("08:00 AM", "%I:%M %p").time()
        clinic_hours_start_end = datetime.strptime("05:00 PM", "%I:%M %p").time()

        # Validate valid appointment time
        if not (clinic_hours_start <= appointment_time <= clinic_hours_start_end):
            return "Appointment time is outside of clinic hours."
        if lunch_start <= appointment_time <= lunch_end:
            return "Lunch break, appointment cannot be scheduled."
        return "Appointment scheduled successfully."

    def __str__(self):
        return f"Appointment for {self.customer} on {self.date} at {self.time} for {self.appointment_type}."
    
    def to_dict(self):  
        return {
            "customer": self.customer,
            "time": self.time,
            "date": self.date,
            "appointment_type": self.appointment_type
        }

class NoLunchBreak (DentalAppointment):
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

        clinic_hours_start = datetime.strptime("08:00 AM", "%I:%M %p").time()
        clinic_hours_start_end = datetime.strptime("05:00 PM", "%I:%M %p").time()

        # Validate valid appointment time
        if not (clinic_hours_start <= appointment_time <= clinic_hours_start_end):
            return "Appointment time is outside of clinic hours."
        return "Appointment scheduled successfully."

appointment1 = DentalAppointment("John Doe", "10:30 AM", "2026-09-15", "preventive")
appointment2 = DentalAppointment("Jane Smith", "12:30 PM", "2026-09-15", "cosmetic")
appointment3 = DentalAppointment("Alice Johnson", "04:00 PM", "2026-09-15", "restorative")
appointment4 = NoLunchBreak("Bob Brown", "12:30 PM", "2026-09-16", "orthodontic")
appointment5 = NoLunchBreak("Charlie Davis", "11:00 AM", "2026-09-22", "surgical care")

appointments = [appointment1, appointment2, appointment3, appointment4, appointment5]

appointment_records = [
    appointment.to_dict()
    for appointment in appointments
]

for appointment in appointments:
    print(appointment)
    print(appointment.appntchk())
    print("--------------------------")

for index, appointment in enumerate(appointment_records, start=1):
    print(f"Appointment {index}: {appointment}")


    
    