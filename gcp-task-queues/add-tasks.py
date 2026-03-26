import os
from google.cloud import tasks_v2
from dotenv import load_dotenv
from google.protobuf import timestamp_pb2
import datetime
# Example payload: search query for google.com
payload = {"q": "python programming"}

# Task details
task = {
    "http_request": {  # Specify the type of request.
        "http_method": tasks_v2.HttpMethod.GET,
        "url": f"https://www.google.com/search?q={payload['q']}",  # Add query to URL for GET.
        "headers": {"Content-Type": "application/x-www-form-urlencoded"},
    }
}

# (Optional) Schedule task for a future time
# schedule_time = datetime.datetime.utcnow() + datetime.timedelta(seconds=30)
# timestamp = timestamp_pb2.Timestamp()
# timestamp.FromDatetime(schedule_time)
# task["schedule_time"] = timestamp

# Load environment variables
load_dotenv()

NUM_TASKS = 10

# Set your GCP project, location, and queue
project = os.getenv("GCP_PROJECT_ID")
queue = os.getenv("GCP_TASK_QUEUE")
location = os.getenv("GCP_LOCATION")

client = tasks_v2.CloudTasksClient()
parent = client.queue_path(project, location, queue)

responses = []
for i in range(NUM_TASKS):
    response = client.create_task(parent=parent, task=task)
    responses.append(response)

print(f"Created task: {response.name}")
