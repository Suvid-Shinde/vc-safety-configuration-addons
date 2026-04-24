from vcCommand import *
from vcHelpers.Robot2 import * 



app = getApplication()
cmd = getCommand()
sim = getSimulation()

robot_data_list = []


def OnStart():
 
  global name, activation, l, w, h, create_block, insideHit, comp, comps, get_values, add_comp, save_button, robot_data_list, clear_data

  #Select the Robot
  comps = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)
  if comps:
    for i in comps[0].Name.split():
      if i == 'Monitoring' or i == 'Restricting':
        print('Please select the robot')
        return
    comp = comps[0]
    print('Robot Selected :'+ comp.Name)
  elif app.TeachContext.ActiveRobot:
    comp =  app.TeachContext.ActiveRobot
    print('Robot Selected :'+ comp.Name)
    print('To change selection, select the required robot')
  else:
    print('Please select the robot')
    return

  name=cmd.createProperty(VC_STRING, 'Name')

  l = cmd.createProperty(VC_REAL, 'Length')
  l.Quantity = 'Distance'
  l.Value = 0

  w = cmd.createProperty(VC_REAL, 'Width')
  w.Quantity = 'Distance'
  w.Value = 0

  h = cmd.createProperty(VC_REAL, 'Height')
  h.Quantity = 'Distance'
  h.Value = 0

  create_block = cmd.createProperty(VC_BUTTON, 'Create')

  activation = cmd.createProperty(VC_BOOLEAN, 'Activate')

  create_block.OnChanged = create
  
  activation.OnChanged = set

  get_values = cmd.createProperty(VC_BUTTON, 'Print Values')
  get_values.OnChanged = print_values 

  add_comp = cmd.createProperty(VC_BUTTON, 'Add Box Info')
  add_comp.OnChanged = add_component

  save_button = cmd.createProperty(VC_BUTTON, 'Save')
  save_button.OnChanged = savefile  

  clear_data = cmd.createProperty(VC_BUTTON, 'Clear Data Added in File')
  clear_data.OnChanged = clear_robo_data
  
  executeInActionPanel()


def create(*args):

  # block = comp.findNode('Restricting_Box_Node')
  # if not block:
  block = comp.createNode(VC_COMPONENT, 'Restricting Box Node')

  block.Category = 'Safety Configuration'
  # node = block.createNode(VC_COMPONENT, 'Monitoring Space')
  uri_ = "C:\Users\Su.Shinde\Documents\Visual Components\4.10\My Models\\" +  block.Name + ".vcmx"

  if not l.Value or not w.Value or not h.Value :
    print('Please enter non-zero dimensions')
    return

  block_fea = block.RootFeature.createFeature(VC_BLOCK, 'Restricting Box')

  block_fea.Length = l.Value
  block_fea.Width = w.Value
  block_fea.Height  = h.Value
  block_fea.Material = 'transp_red'
  block.rebuild()
  app.render()
  
  block.incrementRevision()
  block.save(uri_)
  


def set(*args):
  sim.reset()
  l_box = []
  for i in comp.ChildComponents:
    if 'Restricting' in i.Name.split():
      l_box.append(i)

  if l_box == []:
    print('Create restricting box or select the robot')
    return

  
  script_ = comp.findBehaviour('Monitoring Spaces')
  if not script_:
    script_ = comp.createBehaviour(VC_SCRIPT, 'Monitoring Spaces')

  if not activation.Value:
    script_.Script = ""
    print('Monitoring Spaces deactivated')
    return
  else:
    print('Monitoring spaces activated')

  script_.Script = '''
from vcScript import *


app = getApplication()   
comp = getComponent()
sim = app.getSimulation()


def OnSignal( signal ):

  pass

def OnRun():


  l_tool = []

  for i in comp.ChildComponents:
    if 'Tool' in i.Name.split():
      l_tool.append((i, VC_NODELIST_INCLUDE, VC_NODELIST_TREE))

  l_box = []

  for i in comp.ChildComponents:
    if 'Restricting' in i.Name.split():
      l_box.append((i, VC_NODELIST_INCLUDE, VC_NODELIST_TREE))

  detector = sim.newCollisionDetector()
  #Don't include the cube as the object
  detector.NodeListA = l_tool
  detector.NodeListB = l_box

  while True:
    delay(0.01)
    collision = detector.testAllCollisions(20)
    
    if collision:
      print("Collision detected! Stopping simulation.")
      app.stopSimulation()

'''


def print_values(args):

  l_box = []
  for i in comp.ChildComponents:
    if 'Restricting' in i.Name.split():
      l_box.append(i)

  for index,node in enumerate(l_box, start=1):
    box = node.findFeature("Restricting Box")
    if not box:
      print("Restricting box not found")
      return
    else:
      print('Box-{}:'.format(index)) 
      print('World Co-ordinates: X={}, Y={}, Z={}'.format(node.WorldPositionMatrix.P.X, node.WorldPositionMatrix.P.Y, node.WorldPositionMatrix.P.Z))
      print('Length = {}'.format(box.Length))
      print('Width = {}'.format(box.Width))
      print('Height = {}'.format(box.Height))



def add_component(args):

  l_box = []
  for i in comp.ChildComponents:
    if 'Restricting' in i.Name.split():
      l_box.append(i)
  

  for index,node in enumerate(l_box, start=1):
    box = node.findFeature("Restricting Box")
    if not box:
      print("Restricting box not found")
      return
    else:
      line = '-----------------------------------------------\n'
      line += 'Robot Name: ' + comp.Name + '\n'
      line += 'Box{}:'.format(index)  + '\n'
      line += 'World Co-ordinates: X={}, Y={}, Z={}'.format(node.WorldPositionMatrix.P.X, node.WorldPositionMatrix.P.Y, node.WorldPositionMatrix.P.Z)  + '\n'
      line += 'Length = {}'.format(box.Length)  + '\n'
      line += 'Width = {}'.format(box.Width)  + '\n'
      line += 'Height = {}'.format(box.Height)  + '\n'
      robot_data_list.append(line)

  print('Restricting Boxes for '+ str(comp.Name) + ' added to list.')


def savefile(args):

  if not robot_data_list:
      print("No data to save.")
      return

  savecmd = app.findCommand("dialogSaveFile")
  uri = ""
  bool_path = True
  filefilter = 'Text file (*.txt)|*.txt'
  savecmd.execute(uri, bool_path, filefilter, 'Save the file')
  if not savecmd.Param_2:
      print("No file selected, aborting command.")
      return     
  uri = savecmd.Param_1
  fileuri = uri[8:]

  with open(fileuri, 'w') as output:
      for entry in robot_data_list:
          output.write(entry)

      print(str(comp.Name) + ' robot entries saved to file.')


def clear_robo_data(args):

  del robot_data_list[:]
  print('Data cleared!')