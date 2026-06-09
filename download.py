from roboflow import Roboflow

rf = Roboflow(api_key="")
project = rf.workspace("warren-wiens-d0d4p").project("squirrel-detector-1.1")
version = project.version(2)
dataset = version.download("yolov11")
