from abc import ABC,abstractmethod 
class Employee(ABC):
    def __init__(self,employee_id,name):
        self.employee_id = employee_id 
        self.name = name

    @abstractmethod
    def calculate_salary(self):
        pass  
    def display_info(self):
        print(f"Mã NV: {self.employee_id :<10} | Họ tên: {self.name :<20} | Loại: {self.employee_type :<20}")

class FullTimeEmployee(Employee):
    employee_type = 'Full-time'
    def __init__(self, employee_id, name,base_salary,bonus):
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus
    
    def calculate_salary(self):
        return self.base_salary + self.bonus

class PartTimeEmployee(Employee):
    employee_type = 'Pass-time'
    def __init__(self, employee_id, name,working_hours,hourly_rate):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.working_hours*self.hourly_rate

class InternEmployee(Employee):
    employee_type = 'Intern'
    def __init__(self, employee_id, name,allawance):
        super().__init__(employee_id, name)
        self.allawance = allawance

    def calculate_salary(self):
        return self.allawance
    
employees = [
    FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
    PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
    InternEmployee("E003", "Le Van C", 3000000)
]




while True:
    choice = input("""
=== EMPLOYEE SALARY MANAGER ===
1. Xem danh sách nhân viên
2. Tính lương toàn bộ nhân viên
3. Thoát chương trình
================================
Chọn chức năng (1-3):
""")
    if choice == '1':
        for emp in employees:
            emp.display_info()
    elif choice == '2':
        print("--- Bảng lương nhân viên ---")
        for emp in employees:
            salary = emp.calculate_salary()
            print(f"{emp.employee_id:<5} | {emp.name :<20} | {salary:,.0f} VND")
    elif choice == '3':
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ , vui lòng thử lại")