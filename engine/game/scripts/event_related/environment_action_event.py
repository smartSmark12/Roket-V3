from game.scripts.event_related.action_event import ActionEvent

class EnvActionEvent(ActionEvent):
    def __init__(self, appInstance, actionCondition:float, actionType:int, actionParams:dict):
        super().__init__(appInstance, actionCondition, actionType, actionParams)