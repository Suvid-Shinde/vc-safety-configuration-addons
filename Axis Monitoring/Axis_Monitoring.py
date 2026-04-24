from vcCommand import *


cmd = getCommand()
app = getApplication()


def OnStart():
    
    global braking_time, t1, tolerance, v_red, axis, comps, comp 

    comps = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)

    if not comps:
        print('Please select the Robot')
        return

    elif comps[0].Category == 'Robots' or app.TeachContext.ActiveRobot:
        comp = comps[0]
        print('Robot Selected:' + str(comp.BOMname))
        
