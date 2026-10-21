import random
import time
class Job():
    def __init__(self, j_id, p_state):
        self.j_id = j_id
        self.p_state = p_state
jobs = []
def create_jobs():
    for i in range(60):
        a = Job(i, random.choice("AB"))
        jobs.append(a)
        # return jobs


create_jobs()
for s in jobs:
 print(s.j_id,s.p_state)
str_to_be_sent = []
# check = [1,2,3,4,5,6,7,8,9,10,11,12]
def decide_sending(num_jobs):
    to_be_sent = jobs[1:num_jobs]
    del jobs[1:num_jobs]
    print(to_be_sent)

    for i in to_be_sent:
        print(i.j_id, i.p_state)
        str_to_be_sent.append((str(i.j_id)+ i.p_state))
        # print(i.j_id, i.p_state)
    print(str_to_be_sent)
        

for i in range(100):
    num_jobs = random.randint(1,15)

    print(f"time{i}")
    decide_sending(num_jobs)
    str_to_be_sent.clear()
# print(to_be_sent)
# # for i in range(5):
# # print(f"time {i}")
# # decide_sending(num_jobs)
