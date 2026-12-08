class Character:
    def __init__(self, name, power, health, coins):
        self.name = name
        self.power = power
        self.health = health
        self.coins = coins
        self.level = 1  # ویژگی جدید با مقدار اولیه ۱

    def show_info(self):
        print(f"{self.name} | Level: {self.level} | Power: {self.power} | "
              f"Health: {self.health} | Coins: {self.coins}")

    def is_alive(self):
        return self.health > 0

    def attack(self, other):
        other.health -= self.power
        print(f"{self.name} attacked {other.name}. "
              f"{other.name}'s health: {other.health}")

    def earn_coins(self, amount):
        self.coins += amount

    def buy_potion(self):
        if self.coins >= 20:
            self.coins -= 20
            self.health += 30
            print(f"{self.name} bought a potion. "
                  f"Health: {self.health}, Coins: {self.coins}")
        else:
            print("Not enough coins")

    def level_up(self):
        self.level += 1
        self.power += 5
        print(f"{self.name} reached level {self.level}. New power: {self.power}")


# ============================================================
# تمرین ۲: کلاس Student
# ============================================================
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = {}

    def add_grade(self, course, grade):
        if grade < 0 or grade > 20:
            print("Invalid grade")
            return
        self.grades[course] = grade

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades.values()) / len(self.grades)

    def best_course(self):
        if not self.grades:
            return None
        return max(self.grades, key=self.grades.get)

    def failed_courses(self):
        return [course for course, grade in self.grades.items() if grade < 10]

    def status(self):
        avg = self.average()
        if avg >= 17:
            return "Excellent"
        elif avg >= 14:
            return "Good"
        elif avg >= 12:
            return "Normal"
        else:
            return "Probation"

    def report(self):
        print(f"Student: {self.name} (ID: {self.student_id})")
        for course, grade in self.grades.items():
            print(f"{course}: {grade}")
        print(f"Average: {self.average()}")
        print(f"Best course: {self.best_course()}")
        print(f"Failed courses: {self.failed_courses()}")
        print(f"Status: {self.status()}")


# ============================================================
# بخش امتیازی: کلاس Classroom
# ============================================================
class Classroom:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def top_student(self):
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.average())

    def class_average(self):
        if not self.students:
            return 0
        total = sum(s.average() for s in self.students)
        return total / len(self.students)


# ============================================================
# اجرای تست‌ها
# ============================================================
def main():
    # ---------- تست تمرین ۱ ----------
    print("=" * 40)
    print("تمرین ۱: کلاس Character")
    print("=" * 40)

    arya = Character("Arya", 10, 100, 50)
    bran = Character("Bran", 8, 100, 15)

    arya.attack(bran)
    bran.attack(arya)
    arya.attack(bran)

    bran.buy_potion()   # سکه کافی ندارد
    arya.buy_potion()   # سکه کافی دارد
    bran.level_up()

    print()
    arya.show_info()
    bran.show_info()

    # ---------- تست تمرین ۲ ----------
    print()
    print("=" * 40)
    print("تمرین ۲: کلاس Student")
    print("=" * 40)

    sara = Student("Sara Ahmadi", "40312345")
    sara.add_grade("Math", 18)
    sara.add_grade("Physics", 9)
    sara.add_grade("Programming", 20)
    sara.add_grade("English", 15)
    sara.report()

    print()
    ali = Student("Ali Rezaei", "40367890")
    ali.add_grade("Math", 12)
    ali.add_grade("Physics", 14)
    ali.add_grade("Programming", 11)
    ali.add_grade("English", 13)
    ali.report()

    print()
    print("--- تست نمره نامعتبر ---")
    sara.add_grade("Chemistry", 25)   # Invalid grade

    # ---------- تست بخش امتیازی ----------
    print()
    print("=" * 40)
    print("بخش امتیازی: کلاس Classroom")
    print("=" * 40)

    classroom = Classroom()
    classroom.add_student(sara)
    classroom.add_student(ali)

    top = classroom.top_student()
    print(f"Top student: {top.name} (Average: {top.average()})")
    print(f"Class average: {classroom.class_average()}")


if __name__ == "__main__":
    main()