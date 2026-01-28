from controller.Controller import Controller
from model.Model import Model
from prettyview.View import View

model = Model()
view = View()
controller = Controller(model, view)
controller.start()
