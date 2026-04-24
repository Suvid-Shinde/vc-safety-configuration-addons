from vcCommand import *
import vcMatrix
import vcVector


app = getApplication()
cmd = getCommand()
sim = getSimulation()

cell_data_list = []

def OnStart():

  global corner1, corner2, x1, y1, z_min, x2, y2, z_max, create_cell, activate, visible, comp, ref_sys, comps, corners, save_button


  #Select the Robot
  comps = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)
  if comps:
    for i in comps[0].Name.split():
      if i == 'Cell' or i == 'Cell Configuration':
        print('Please select the robot')
        return
    comp = comps[0]
    print('Robot Selected :'+ comp.Name)
  elif app.TeachContext.ActiveRobot:
      comp =  app.TeachContext.ActiveRobot
      print('Robot Selected :'+ comp.Name)
  else:
      print('Please select the robot')
      return

  ref_sys = cmd.createProperty(VC_STRING , 'Reference System')
  ref_sys.Value = '$World'

  z_min = cmd.createProperty(VC_REAL, 'Z_min')
  z_min.Quantity = 'Distance'
  z_min.Value = 0

  z_max = cmd.createProperty(VC_REAL, 'Z_max')
  z_max.Quantity = 'Distance'
  z_max.Value = 0

  corners = cmd.createProperty(VC_INTEGER, 'Corners', VC_PROPERTY_STEP)
  corners.StepValues = [3,4,5,6,7,8]

  create_cell = cmd.createProperty(VC_BUTTON, 'Create')

  activate = cmd.createProperty(VC_BOOLEAN, 'Activate')

  visible = cmd.createProperty(VC_BOOLEAN, 'Visible')
  visible.OnChanged = visibility

  create_cell.OnChanged = create
  activate.OnChanged = set

  save_button = cmd.createProperty(VC_BUTTON, 'SAVE FILE')
  save_button.OnChanged = savefile

  executeInActionPanel()





def create(*args):


  cell_node = app.findComponent('Cell Configuration')
  if not cell_node:
      cell_node = app.createComponent()
      cell_node.Name = 'Cell Configuration'

  # cell_node.VCID = '50b7766d-4f9c-4cbb-a136-3ea8f3be2eea'
  cell_node.Category = 'Safety Configuration'

  uri_ = "C:\Users\Su.Shinde\Documents\Visual Components\4.10\My Models" + cell_node.Name + ".vcmx"
  #cell_node.PositionMatrix = comp.WorldPositionMatrix
  comp.attach(cell_node,True)


  corner_value = cell_node.createProperty(VC_INTEGER, 'Corners')
  corner_value.Value = corners.Value

  z_min_n = cell_node.createProperty(VC_REAL, 'Z_min')
  z_min_n.Quantity = 'Distance'
  z_min_n.Value = z_min.Value

  z_max_n = cell_node.createProperty(VC_REAL, 'Z_max')
  z_max_n.Quantity = 'Distance'
  z_max_n.Value = z_max.Value

  cell_behav = cell_node.findBehaviour('Cell Configuration Script')
  if not cell_behav:
    cell_behav = cell_node.createBehaviour(VC_SCRIPT, 'Cell Configuration Script')

  cell_behav.Script = '''
from vcScript import *

global comp, app, sim
comp = getComponent()
app = getApplication()
sim = getSimulation()
mat = app.findMaterial('transp_green')
comp.Material = mat


corner_value = comp.getProperty('Corners')

lx = [5000,-5000,-5000,5000,7000,-7000]
ly = [5000,5000,-5000,-5000,0,0]

if corner_value.Value == 6:
  lx = [5000,-5000,-7000,-5000,5000,7000]
  ly = [5000,5000,0,-5000,-5000,0]

if corner_value.Value == 7:
  lx = [5000,2225,-2225,-4886,-3961,773,4074]
  ly = [0,4531,4531,1558,-3270,-4939,-2666]

if corner_value.Value == 8:
  lx = [5000, 3536, 0, -3536, -5000, -3536, 0, 3536]
  ly = [0, 3536, 5000, 3536, 0, -3536, -5000, -3536]

x_dist = []
y_dist = []

for n in range(1,corner_value.Value + 1):
  corner = comp.createProperty(VC_INTEGER, 'Corner %d' %n)
  corner.Value = n
  
  x = comp.createProperty(VC_INTEGER, 'X_%d' %n)
  x.Value = lx[n-1]
  x_dist.append(int(x.Value))
 

  y = comp.createProperty(VC_INTEGER, 'Y_%d' %n)
  y.Value = ly[n-1]
  y_dist.append(int(y.Value))
 


z_min = comp.getProperty('Z_min')
z_max = comp.getProperty('Z_max')


cell_transform = comp.RootFeature.createFeature(VC_TRANSFORM, 'Cell Transform')

cell_extrude = cell_transform.createFeature(VC_EXTRUDE , 'Cell Extrude')
cell_extrude.ShowBackFaces = True

cell_geo = cell_extrude.createFeature(VC_GEOMETRY, 'Cell Geometry')

cell = cell_geo.Geometry.createGeometrySet(VC_TRIANGLESET)

pos_list = []
for i in range(len(x_dist)):
  pos_list.append(x_dist[i])
  pos_list.append(y_dist[i])
  pos_list.append(int(z_min.Value))

cell.PositionTable = pos_list

poly_list =[corner_value.Value]
for i in range(corner_value.Value):
  poly_list.append(i)

cell.PolygonTable = poly_list                                            

cell_geo.ShowBackfaces = True
cell_geo.rebuild()

cell_extrude.Direction = 'Vector(0,0,1)' 
cell_extrude.Length = z_max.Value - z_min.Value
cell_extrude.rebuild()

cell.PositionTable = pos_list
cell.PolygonTable = poly_list
cell_geo.rebuild()
cell_extrude.rebuild()
cell_transform.rebuild()

  
comp.rebuild()



def RebuildGeometry(args):

  x_dist = []
  y_dist = []

  for n in range(1,corner_value.Value + 1):
    
    x = comp.getProperty('X_%d' %n)
    x_dist.append(int(x.Value))

    y = comp.getProperty('Y_%d' %n)
    y_dist.append(int(y.Value))

  cell_transform = comp.findFeature('Cell Transform')

  cell_extrude = comp.findFeature('Cell Extrude')

  cell_geo = comp.findFeature('Cell Geometry')

  cell = cell_geo.Geometry.GeometrySets[0]

  pos_list = []
  for i in range(len(x_dist)):
    pos_list.append(x_dist[i])
    pos_list.append(y_dist[i])
    pos_list.append(int(z_min.Value))

  cell.PositionTable = pos_list
  
  poly_list =[corner_value.Value]
  for i in range(corner_value.Value):
    poly_list.append(i)

  cell.PolygonTable = poly_list                                             

  cell_extrude.Length = z_max.Value - z_min.Value

  comp.rebuild() 



global x1,x2,x3,x4,x5,x6,x7,x8,y1,y2,y3,y4,y5,y6,y7,y8 
x1 = comp.getProperty('X_1')
x1.OnChanged = RebuildGeometry
x2 = comp.getProperty('X_2')
x2.OnChanged = RebuildGeometry
x3 = comp.getProperty('X_3')
x3.OnChanged = RebuildGeometry
x4 = comp.getProperty('X_4')
x4.OnChanged = RebuildGeometry

y1 = comp.getProperty('Y_1')
y1.OnChanged = RebuildGeometry
y2 = comp.getProperty('Y_2')
y2.OnChanged = RebuildGeometry
y3 = comp.getProperty('Y_3')
y3.OnChanged = RebuildGeometry
y4 = comp.getProperty('Y_4')
y4.OnChanged = RebuildGeometry

if corner_value.Value == 5 or corner_value.Value >= 5:
  x5 = comp.getProperty('X_5')
  x5.OnChanged = RebuildGeometry
  y5 = comp.getProperty('Y_5')
  y5.OnChanged = RebuildGeometry

if corner_value.Value == 6 or corner_value.Value >= 6:
  x6 = comp.getProperty('X_6')
  x6.OnChanged = RebuildGeometry
  y6 = comp.getProperty('Y_6')
  y6.OnChanged = RebuildGeometry

if corner_value.Value == 7 or corner_value.Value >= 7:  
  x7 = comp.getProperty('X_7')
  x7.OnChanged = RebuildGeometry
  y7 = comp.getProperty('Y_7')
  y7.OnChanged = RebuildGeometry

if corner_value.Value == 8 or corner_value.Value >= 8:
  x8 = comp.getProperty('X_8')
  x8.OnChanged = RebuildGeometry
  y8 = comp.getProperty('Y_8')
  y8.OnChanged = RebuildGeometry

 
z1 = comp.getProperty('Z_min')
z1.OnChanged = RebuildGeometry
z2 = comp.getProperty('Z_max')
z2.OnChanged = RebuildGeometry

corner_value.OnChanged = RebuildGeometry
'''
  cell_node.incrementRevision()
  cell_node.save(uri_)

def set(*args):

    sim.reset()
    cell_node = app.findComponent('Cell Configuration')
    if not cell_node:
        print('Create cell')
        return
    
    cell = cell_node.findFeature("Cell Extrude")
    if not cell:
        print('Cell not created')
        return

    script_ = comp.findBehaviour('Cell Configuration Script')
    if not script_:
        script_ = comp.createBehaviour(VC_SCRIPT, 'Cell Configuration Script')

    if not activate.Value:
        script_.Script = ""
        print('Cell configuration deactivated')
        return
    else:
        print('Cell configuration activated')    
    
    script_.Script = '''
from vcScript import *


app = getApplication()   
comp = getComponent()
sim = app.getSimulation()


def OnSignal( signal ):

  pass

def OnRun():


  cell_node = app.findComponent('Cell Configuration')
  if not cell_node:
    print('Cell Configuration not found')
    return
  cell = cell_node.findFeature("Cell Extrude")
  if not cell:
    print("Cell not found")
    return
 
  tool = comp.findNode('mountplate')
  detector = sim.newCollisionDetector()
  #Don't include the cube as the object
  detector.NodeListA = [(tool, VC_NODELIST_INCLUDE, VC_NODELIST_TREE)]
  detector.NodeListB = [(cell_node, VC_NODELIST_INCLUDE, VC_NODELIST_TREE)]

  while True:
    delay(0.01)
    collision = detector.testAllCollisions(20)
    
    if collision:
      print("Collision detected! Stopping simulation.")
      app.stopSimulation()

'''


  
def visibility(args):

  cell_node = app.findComponent('Cell Configuration')
  if not cell_node:
    print('Create cell')
    return

  cell = cell_node.findFeature('Cell Extrude')
  if not cell:
    print('Create cell')
    return

  if visible.Value:
    cell_node.Visible = True

  else:
    cell_node.Visible = False
  
  cell_node.rebuild()
  app.render()


def savefile(args):

  # app.findComponent('Cell Configuration')
  # for i in app.Components:
  cell_node = app.findComponent('Cell Configuration')
  if not cell_node:
    print('Create Cell!')
    return

  line = '--------------------------------------------------------\n'
  line += 'Robot Name: ' + comp.Name + '\n'
  line += 'Cell Configuration:' + '\n'
  line += 'Reference System: $World' + '\n'
  line += 'Z min : {}mm'.format(cell_node.Z_min) + '\n'
  line += 'Z max : {}mm'.format(cell_node.Z_max) + '\n' 
  line += 'Configure Points:' + '\n'

  for i in range(1,cell_node.Corners + 1):
    line += 'Corner {}: '.format(i) + '\n'
    x = cell_node.getProperty('X_%d' %i)
    y = cell_node.getProperty('Y_%d' %i)
    line += ('X= %.1fmm , ' %x.Value) + ('Y= %.1fmm' %y.Value)+ '\n'

  cell_data_list.append(line)

  if not cell_data_list:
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
      for entry in cell_data_list:
          output.write(entry)

  print('Cell Configuration Data saved to file.')                                                              