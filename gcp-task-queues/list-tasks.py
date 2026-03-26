import os
from google.cloud import tasks_v2
from dotenv import load_dotenv


# Load environment variables from .env file
load_dotenv()

# Set variables from environment or hardcode here
project = os.getenv("GCP_PROJECT_ID")
queue = os.getenv("GCP_TASK_QUEUE")
location = os.getenv("GCP_LOCATION")

client = tasks_v2.CloudTasksClient()
parent = client.queue_path(project, location, queue)

print(f"Listing tasks in queue: {queue}")
for task in client.list_tasks(parent=parent):
    print(f"Task name: {task.name}")