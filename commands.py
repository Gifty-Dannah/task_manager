import db

def save_task(task):
    #save task to database 
    db.tasks.insert_one(task)
    #Return response
    return True

def delete_task(id):
    #Delete task from database
    db.tasks.delete_one({"_id": id})
    # Return response
    return True

def get_tasks():
    # get all task from database
    all_tasks = db.tasks.find()
    # return response
    return all_tasks

def update_task(id, update):
    # update all task
    db.tasks.update_one({"_id":id}, update)
    # return response
    return True

def update_task(id, update):
    #