class EmployeeSalary:
    hourly_payment = 400    
   
    def __init__(self, name, hours, rest_days, email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
        

    @classmethod
    def get_hours(cls, name, hours, rest_days, email):
        if hours == '':
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours, rest_days, email):
        if email == '':
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)
    
    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        EmployeeSalary.hourly_payment = new_hourly_payment
        
        
    def salary(self):
        return (self.hours * EmployeeSalary.hourly_payment)

    
worker_1 = EmployeeSalary.get_hours('Alex', '', 3, 'asdasd')    
print(worker_1.hours)
worker_2 = EmployeeSalary.get_email('Петр', '', 3, '') 
print(worker_2.email)
EmployeeSalary.set_hourly_payment(200)
print(EmployeeSalary.hourly_payment)
worker_3 = EmployeeSalary('Анна', 6, 3, 'asdasd')
print(worker_3.salary())
