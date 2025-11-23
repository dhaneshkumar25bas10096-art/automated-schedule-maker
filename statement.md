  
A Python program to automatically generate a conflict-free timetable for college classes using constraint programming.  
This project builds an academic schedule for multiple departments, ensuring only four periods per day (Monday to Friday) and leaving weekends free. It supports different subjects, each assigned to a teacher, while avoiding teacher availability conflicts.

**Features**  
 Multiple classes and subject assignments  
 Teacher availability constraints  
 Automated conflict-free period allocation  
 Tabulated output of weekly schedule  
 Customizable time slots for each period

 **Tool Used**  
 Python 3.x  
 constraint (third-party library)  
 tabulate (third-party library)  
 random (standard library)

**Installation**  
 Clone the repository:  
 Install required libraries:

**Usage**  
The problem statement for our college timetable project could be framed as follows:

The manual creation of college timetables is a time-consuming and error-prone process that often leads to error,crashing, inflexibility to teacher  and class requirements. There is a need for an automated system that can generate a weekly schedule for various departments and faculty members. The system must handle constraints such as teacher unavailability, subject period requirements, and prevent overlapping classes for the same course, thereby improving accuracy, saving administrative effort, and providing an efficient and flexible timetable for students and faculty

**Scope of project**

The scope of the automated college timetable project includes automating the scheduling process for different classes and subjects by seeing the teacher availability, fixed periods per day, and working days of the week. It aims to omit the  manual timetable clashes and errors by  schedules efficiently. The project supports multiple departments and will output readable, tabulated timetables. This system primarily benefits administrators by reducing the time and effort required for timetable creation and ensuring optimal resource utilization.

**Target users**  
1)collage administration  
2)academic planner

This system is designed to simplify and automate the complex scheduling process for all these stakeholders, ensuring efficient timetable creation and resource management.

**high level features**  
Automated conflict-free timetable generation considering teacher availability and period constraints.  
Support for multiple classes/departments with customizable subjects and teachers.  
Clear tabulated output format showing weekly schedule by days and periods.  
Handling teacher unavailability and fallback random assignment if constraints cannot be perfectly met.

* Modular design enabling easy addition or modification of classes, subjects, or scheduling rules.  
* User-friendly output suitable for administrators, faculty, and students.  
* Documentation generation including detailed README, problem statement, and project report.  
  


