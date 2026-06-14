class Task:
    def __init__(self, title, status, assigned_to):
        self.title = title
        self.status = status
        self.assigned_to = assigned_to

    def __str__(self):
        return f"Task: {self.title}, Status: {self.status}, Assigned To: {self.assigned_to}"