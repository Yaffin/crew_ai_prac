from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel, Field
from typing import Dict

# Define the state schema
class StudentState(BaseModel):
    student_name: str = ""
    grades: Dict[str, float] = Field(default_factory=dict)
    average_grade: float = 0.0
    pass_status: bool = False
    total_subjects: int = 0
    report: str = ""

class StudentGradeFlow(Flow[StudentState]):
    
    @start()
    def initialize_student(self):
        """Initialize student with name and empty grades"""
        # TODO: Set student name (you can hardcode or make it dynamic)
        # TODO: Initialize empty grades dictionary
        # TODO: Print initialization message
        pass
    
    @listen(initialize_student)
    def add_grades(self):
        """Add grades for different subjects"""
        # TODO: Add grades for at least 4 subjects
        # Example subjects: Mathematics, Science, English, History
        # TODO: Update total_subjects count
        # TODO: Print added grades
        pass
    
    @listen(add_grades)
    def calculate_average(self):
        """Calculate the average grade"""
        # TODO: Calculate average from all grades
        # TODO: Update the average_grade in state
        # TODO: Print the calculated average
        pass
    
    @listen(calculate_average)
    def determine_pass_fail(self):
        """Determine if student passes (average >= 60)"""
        # TODO: Set pass_status based on average (>= 60 is pass)
        # TODO: Print pass/fail status
        pass
    
    @listen(determine_pass_fail)
    def generate_report(self):
        """Generate a comprehensive student report"""
        # TODO: Create a formatted report string with:
        # - Student name
        # - All subject grades
        # - Average grade
        # - Pass/Fail status
        # - Number of subjects
        # TODO: Store in self.state.report
        # TODO: Return the report
        pass

if __name__ == "__main__":
    flow = StudentGradeFlow()
    result = flow.kickoff()
    
    print("\n" + "="*60)
    print("📊 STUDENT GRADE REPORT")
    print("="*60)
    print(result)
    print("\n" + "="*60)