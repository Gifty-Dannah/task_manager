from db import tasks 


def show_tasks():
  #get all task from database
  all_tasks = tasks.find()
  #return response
  return all_tasks