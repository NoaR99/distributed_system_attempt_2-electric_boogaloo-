import threading
"""
shared list to track jobs used for in_progress_jobs and client_jobs
"""

class JobList:
    def __init__(self):
        self.job_list = []
        self.condition = threading.Condition()

    def add(self, j):
        with self.condition:
            self.job_list.append(j)
            self.condition.notify_all()

    def remove(self, j):
        with self.condition:
            self.job_list.remove(j)
            self.condition.notify_all()
            self.condition.notify_all()
        return j
    
    def check (self, item):
        return item in self.job_list