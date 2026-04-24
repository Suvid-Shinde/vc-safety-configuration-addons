from vcCommand import *


app = getApplication()
cmd = getCommand()


def OnStart():
  global p_only_selected, p_set, p_cartesian_speed_max
  
  p_only_selected = cmd.getProperty('Only Selected Robots')
  p_set = cmd.getProperty('Set')
  p_cartesian_speed_max = cmd.getProperty('Max_CartesianSpeed')

  
  if not p_only_selected:     #loop active when 'only selected robot' is off
    
    p_only_selected = cmd.createProperty(VC_BOOLEAN, 'Only Selected Robots')
    p_only_selected.Value = False

    p_cartesian_speed_max = cmd.createProperty(VC_REAL, 'Max_CartesianSpeed')
    p_cartesian_speed_max.Quantity = 'Speed'
    p_cartesian_speed_max.Value = 1000.0

    p_set = cmd.createProperty(VC_BUTTON, 'Set')
  
  p_set.OnChanged = set

  executeInActionPanel() 


def set(*args):
  if p_only_selected.Value:
    comps = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)
    if not comps and app.TeachContext.ActiveRobot:
      comps = [app.TeachContext.ActiveRobot]
  else: 
      comps = app.Components
  speed_list=[]
  for comp in comps:
    #Robot programs
    exes = comp.findBehavioursByType(VC_ROBOTEXECUTOR)
    for exe in exes:
      rous = exe.Program.Routines
      rous.insert(0, exe.Program.MainRoutine)
      for rou in rous:
        for stmt in rou.Statements:
          if stmt.Type == VC_STATEMENT_LINMOTION:
            speed_list.append(stmt.MaxSpeed)

  if speed_list == []:
    print("Linear velocities not set on robot!")
  elif max(speed_list)>p_cartesian_speed_max.Value:
        print("Set Speed above maximum safe speed")
        print('Current Speed:'+ float(max(speed_list)))
        print('Max Speed:'+ float(p_cartesian_speed_max.Value))


