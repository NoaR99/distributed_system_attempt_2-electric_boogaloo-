import threading
"""
shared dictionary and lists to track job coming in and going out
"""

class JobDict:
    def __init__(self):
        self.job_list = {}
        self.condition = threading.Condition()

    def add(self, j, cs):
        with self.condition:
            self.job_list[j] = cs
            self.condition.notify_all()

    def remove(self, j):
        with self.condition:
            job = self.job_list[j]
            self.job_list.pop(j)
            self.condition.notify_all()
        return job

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