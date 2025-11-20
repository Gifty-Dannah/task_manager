from db import tasks

def add_task(task):
  #save task to database
  tasks.insert_one(task)
  #Return response
  return True