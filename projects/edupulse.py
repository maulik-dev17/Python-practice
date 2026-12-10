import csv
from abc import ABC, abstractmethod


class Person(ABC):
    """Abstract base class representing a person in the academic system."""

    def __init__(self, person_id: str, name: str):
        self.person_id = person_id.strip().upper()
        self.name = name.strip().title()

    @abstractmethod
    def get_summary(self) -> str:
        pass


class Student(Person):
    """Represents a student with subject marks, GPA calculation, and scholarship evaluation."""

    def __init__(self, person_id: str, name: str, family_income: float, marks: dict[str, float]):
        super().__init__(person_id, name)
        if family_income < 0:
            raise ValueError("Family income cannot be negative.")
        for subject, score in marks.items():
            if not (0 <= score <= 100):
                raise ValueError(f"Invalid score for {subject}: {score}. Must be between 0 and 100.")
        self.family_income = float(family_income)
        self.marks = {sub.strip().title(): float(score) for sub, score in marks.items()}

    @property
    def percentage(self) -> float:
        if not self.marks:
            return 0.0
        return round(sum(self.marks.values()) / len(self.marks), 2)

    @property
    def grade(self) -> str:
        pct = self.percentage
        if pct >= 90:
            return "A"
        elif pct >= 80:
            return "B"
        elif pct >= 70:
            return "C"
        elif pct >= 60:
            return "D"
        elif pct >= 40:
            return "E"
        return "F"

    def evaluate_scholarship(self) -> int:
        pct = self.percentage
        inc = self.family_income
        if pct >= 90 and inc < 200000:
            return 100
        elif pct >= 80 and inc < 300000:
            return 75
        elif pct >= 70 and inc < 500000:
            return 50
        elif pct >= 60:
            return 25
        return 0

    def get_summary(self) -> str:
        return (
            f"[{self.person_id}] {self.name:<18} | Avg: {self.percentage:>5.1f}% "
            f"| Grade: {self.grade} | Scholarship: {self.evaluate_scholarship()}%"
        )


class AcademicRegistry:
    """Manages student records, cohort analytics, and CSV reporting."""

    def __init__(self):
        self.students: dict[str, Student] = {}

    def register_student(self, student: Student) -> None:
        if student.person_id in self.students:
            raise ValueError(f"Student ID '{student.person_id}' already exists.")
        self.students[student.person_id] = student

    def get_topper(self) -> Student | None:
        if not self.students:
            return None
        return max(self.students.values(), key=lambda s: s.percentage)

    def subject_averages(self) -> dict[str, float]:
        totals: dict[str, float] = {}
        counts: dict[str, int] = {}
        for student in self.students.values():
            for subject, score in student.marks.items():
                totals[subject] = totals.get(subject, 0.0) + score
                counts[subject] = counts.get(subject, 0) + 1
        return {sub: round(totals[sub] / counts[sub], 2) for sub in totals}

    def export_to_csv(self, filename: str = "academic_report.csv") -> None:
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Student ID", "Name", "Percentage", "Grade", "Family Income (₹)", "Scholarship (%)"])
            for s in sorted(self.students.values(), key=lambda x: x.percentage, reverse=True):
                writer.writerow([s.person_id, s.name, s.percentage, s.grade, s.family_income, s.evaluate_scholarship()])
        print(f"Exported {len(self.students)} student records to '{filename}'.")


if __name__ == "__main__":
    registry = AcademicRegistry()

    sample_students = [
        Student("STU101", "Aarav Sharma", 180000, {"Physics": 92, "Math": 95, "Computer": 94}),
        Student("STU102", "Priya Patel", 280000, {"Physics": 84, "Math": 81, "Computer": 88}),
        Student("STU103", "Rohan Verma", 600000, {"Physics": 72, "Math": 68, "Computer": 75}),
    ]

    for st in sample_students:
        registry.register_student(st)

    print("=== COHORT PERFORMANCE ===")
    for st in registry.students.values():
        print(st.get_summary())

    topper = registry.get_topper()
    if topper:
        print(f"\nCohort Topper: {topper.name} ({topper.percentage}%)")

    print("Subject Averages:", registry.subject_averages())
    registry.export_to_csv()