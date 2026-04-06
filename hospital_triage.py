# Hospital Triage System
# CSC 223 - Module 5
# Your Name: Josh Richards

# This program simulates a hospital triage queue using priority levels.
# Patients with higher priority and treated first.

class Patient:
    def __init__(self, name: str, priority: int, reason: str):
        self.name = name
        self.priority = priority
        self.reason = reason
        
    def __str__(self):
        return f"{self.name} (Priority {self.priority}) - {self.reason}"
    
class TriageSystem:
    def __init__(self):
        # Priority queue: list of Patient objects
        self.queue = []
        
    def is_empty(self) -> bool:
        return len(self.queue) == 0
    
    def add_patient(self, patient: Patient) -> None:
        self.queue.append(patient)
        # Sort by priority (1 = highest priority)
        self.queue.sort(key=lambda p: p.priority)
        
    def treat_next_patient(self) -> Patient:
        if self.is_empty():
            return None
        return self.queue.pop(0)
    
    def view_queue(self) -> None:
        if self.is_empty():
            print("No patients in the queue.")
            return
        
        print("\nCurrent Triage Queue:")
        for p in self.queue:
            print(" -", p)
            
def main():
    triage = TriageSystem()
    
    while True:
        print("\n--- Hospital Triage System ---")
        print("1. Add Patient")
        print("2. Treat Next Patient")
        print("3. View Queue")
        print("4. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            name = input("Enter patient name: ")
            priority = int(input("Enter priority (1 = highest, 5 = lowest): "))
            reason = input("Enter reason for visit: ")
            
            patient = Patient(name, priority, reason)
            triage.add_patient(patient)
            print(f"\nPatient added: {patient}")
            
        elif choice == "2":
            next_patient = triage.treat_next_patient()
            if next_patient is None:
                print("\nNo patients to treat.")
            else:
                print(f"\nTreating patient: {next_patient}")
        
        elif choice == "3":
            triage.view_queue()
            
        elif choice == "4":
            print("\nExiting system...")
            break
        
        else:
            print("\nInvalid choice. Please try again.")
            
if __name__ == "__main__":
    main()
    