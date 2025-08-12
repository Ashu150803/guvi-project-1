# Let's create a basic structure for the Student Marks and Grades Summary System
# This will include the core logic and data processing components

import pandas as pd
import numpy as np
import json

class StudentGradeSystem:
    def __init__(self):
        self.students = []
        self.subjects = ["Mathematics", "Science", "English"]
    
    def add_student(self, name, marks):
        """Add a student with their marks for 3 subjects"""
        if len(marks) != 3:
            raise ValueError("Must provide marks for exactly 3 subjects")
        
        student = {
            "name": name,
            "marks": {
                self.subjects[0]: marks[0],
                self.subjects[1]: marks[1],
                self.subjects[2]: marks[2]
            }
        }
        
        # Calculate average
        student["average"] = sum(marks) / len(marks)
        
        # Assign grade
        student["grade"] = self.calculate_grade(student["average"])
        
        # Add percentage
        student["percentage"] = (student["average"] / 100) * 100
        
        self.students.append(student)
        return student
    
    def calculate_grade(self, average):
        """Calculate letter grade based on average marks"""
        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B+"
        elif average >= 60:
            return "B"
        elif average >= 50:
            return "C"
        elif average >= 40:
            return "D"
        else:
            return "F"
    
    def find_class_topper(self):
        """Find the student with highest average"""
        if not self.students:
            return None
        
        topper = max(self.students, key=lambda x: x["average"])
        return topper
    
    def get_class_summary(self):
        """Get comprehensive class statistics"""
        if not self.students:
            return None
        
        averages = [student["average"] for student in self.students]
        
        summary = {
            "total_students": len(self.students),
            "class_average": np.mean(averages),
            "highest_score": max(averages),
            "lowest_score": min(averages),
            "topper": self.find_class_topper(),
            "grade_distribution": self.get_grade_distribution()
        }
        
        return summary
    
    def get_grade_distribution(self):
        """Get distribution of grades in the class"""
        grade_count = {}
        for student in self.students:
            grade = student["grade"]
            grade_count[grade] = grade_count.get(grade, 0) + 1
        return grade_count
    
    def export_to_dataframe(self):
        """Export student data to pandas DataFrame for analysis"""
        data = []
        for student in self.students:
            row = {
                "Name": student["name"],
                "Mathematics": student["marks"]["Mathematics"],
                "Science": student["marks"]["Science"],
                "English": student["marks"]["English"],
                "Average": round(student["average"], 2),
                "Grade": student["grade"],
                "Percentage": round(student["percentage"], 2)
            }
            data.append(row)
        
        return pd.DataFrame(data)

# Demo the system
system = StudentGradeSystem()

# Add sample students
sample_students = [
    ("Alice Johnson", [85, 92, 78]),
    ("Bob Smith", [76, 84, 88]),
    ("Carol Davis", [94, 89, 96]),
    ("David Wilson", [67, 72, 69]),
    ("Eva Brown", [88, 85, 91])
]

for name, marks in sample_students:
    system.add_student(name, marks)

# Get class summary
summary = system.get_class_summary()
print("=== STUDENT MARKS AND GRADES SUMMARY SYSTEM ===\n")
print(f"Total Students: {summary['total_students']}")
print(f"Class Average: {summary['class_average']:.2f}")
print(f"Highest Score: {summary['highest_score']:.2f}")
print(f"Lowest Score: {summary['lowest_score']:.2f}")
print(f"\nClass Topper: {summary['topper']['name']} (Average: {summary['topper']['average']:.2f})")
print(f"\nGrade Distribution:")
for grade, count in summary['grade_distribution'].items():
    print(f"  {grade}: {count} students")

# Create DataFrame for better visualization
df = system.export_to_dataframe()
print("\n=== DETAILED STUDENT RECORDS ===")
print(df.to_string(index=False))