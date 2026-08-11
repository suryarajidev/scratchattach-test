import scratchattach as sa
import time
import os
from dotenv import load_dotenv

load_dotenv()
project_id = 1366139664
username = "suryaraji"

session = sa.login(username, os.environ["SCRATCH_PASSWORD"])
cloud = session.connect_scratch_cloud(str(project_id)) # Connect Scratch's cloud
project = session.connect_project(project_id)
prev_loves = project.loves
prev_faves = project.favorites
love = 1
fave = 2
cloud.set_var("test", project_id)

def check_for_update(loves, favorites):
  global project
  project = session.connect_project(project_id)
  if project.loves > loves:
    increase = project.loves - loves
    print(f"Project loves increased by {increase} loves!")
    cloud.set_var("notification", love)

  if project.favorites > favorites:
    increase = project.favorites - favorites
    print(f"Project favorites increased by {increase} favorites!!")
    cloud.set_var("notification", fave)

  return project.loves, project.favorites  

while True:
  prev_loves, prev_faves = check_for_update(prev_loves, prev_faves)
  time.sleep(5)
