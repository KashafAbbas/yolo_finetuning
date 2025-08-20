import os
from dotenv import load_dotenv
from roboflow import Roboflow

# load .env file
load_dotenv()

# get key from .env
api_key = os.getenv("ROBOFLOW_API_KEY")

# connect to roboflow
rf = Roboflow(api_key=api_key)

# your workspace and project from forked dataset
project = rf.workspace("kay-q3rhs").project("traffic-cone-public-tentg")

# version number (use latest available)
dataset = project.version(1).download("yolov8")
