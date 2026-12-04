# Angiosperm Classification AI
Uses YOLO to classify the 5 largest groups of angiosperms.

Here is a link to the dataset the model trained on: https://ostatemailokstate-my.sharepoint.com/:f:/r/personal/june_walenciak_okstate_edu/Documents/Angiosperms?d=wb1b25aafe9b44e048955852212c257fe&csf=1&web=1&e=S7TpOu

WHAT ARE THE PYTHON FILES?:

get_plant_pictures.py: downloads pictures from inaturalist's database given the family name. This was to collect the training data

plant_trainer.py: This trains the model on the data from inaturalist

unfun_testing.py: This tests the entire testing set and gives the accuracy of the model and other parameters, but accuracy was what was being payed attention to.

fun_testing.py: feed an image into the model and it classifies it giving a nice image with the classification and the certainty of the classification.

WHAT ARE THE NON-PYTHON FILES?:

training_history.csv: this was a history of the models and how they were trained and the evolution of the training parameters of the data, the dataset initially only started with about 700 images. Now it is at roughly 1700.

yolo26n-cls.py: yolos model the data is trained on

models: directory of all of the models that were made, the best model is classy_angiosperms


LINKS TO SOURCES:

inaturalist's python API, source of the dataset: https://pyinaturalist.readthedocs.io/en/stable/

Ultralytic's YOLO API, source of the model: https://docs.ultralytics.com/reference
