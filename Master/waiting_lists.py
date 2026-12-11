import threading
"""
shared waitlists that determine how long the wait for a particular servant is
"""

class WaitList:
    def __init__(self, servant_type):
        self.waiting_list = []
        self.wait_time = 0
        self.condition = threading.Condition()
        self.servant_type = servant_type

    def add_to_wait_list(self, job):
        with self.condition:
            self.waiting_list.append(job)
            if job[0] == self.servant_type:
                self.wait_time += 2
            else:
                self.wait_time += 10
            self.condition.notify_all()

    def remove_from_wait_list(self):
        with self.condition:
            while len(self.waiting_list) == 0:
                self.condition.wait()
            job = self.waiting_list.pop(0)
            if job[0] == self.servant_type:
                self.wait_time -= 2
            else:
                self.wait_time -= 10

    def get_wait_time(self):
        return self.wait_time

    def __len__(self):
        return len(self.waiting_list)
    # change

    def get_first(self):
        if len(self.waiting_list) > 0:
            return self.waiting_list[0]

    def get_first_id(self):
        if len(self.waiting_list) > 0:
            first = self.waiting_list[0]
            return first[1]

