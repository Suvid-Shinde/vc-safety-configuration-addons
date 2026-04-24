from vcCommand import *
from vcMatrix import *
import vcVector
import math


sim = getSimulation()
app = getApplication()
cmd = getCommand()

sphere_data_list = []
sphere_count = [1]

def OnStart():
  global tool_node_s, p_name,n_sphere, x, y, z, tcp_xs, tcp_ys, tcp_zs, rad_s, clear_sphere_button, create_s, add_sphere_button,cur_robot, save_button_sphere,  comp,axis_3_node, flange_mtx, flange_frame, visible, rad_c, length_c, start_xc, start_yc, start_zc, end_xc, end_yc, end_zc, capsule_location, create_c, n_capsule, create_l, radius_l, width_l, height_l, n_lozenge

  #Select the Robot
  comps = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)

  if not comps:
    print('Please select the Robot or Saftey Sphere')
    return

  elif comps[0].Category == 'Robots':
    comp = comps[0]
    print('Robot Selected:' + str(comp.BOMname))
    flange_frame = comp.findNode('mountplate')
    axis_3_node = comp.findNode('Axis3')
    
    if not flange_frame:
      print("FlangeFrame origin not found. Please select robot")
      return


  elif comps:
    comp = comps[0]
    
    if 'Tool' in comp.Name.split():
        print('Tool Selected:' + str(comp.BOMname))
  
    else:
      print('Please select the Robot or Saftey Sphere')
      return

  p_name=cmd.createProperty(VC_STRING, 'Name')   # Name the Tool


  rad_s=cmd.createProperty(VC_REAL,'Radius')
  rad_s.Quantity = 'Distance'
  rad_s.OnChanged = update_sphere

  x=cmd.createProperty(VC_REAL,'X')
  x.Quantity = 'Distance'
  x.OnChanged = update_sphere

  y=cmd.createProperty(VC_REAL,'Y')
  y.Quantity = 'Distance'
  y.OnChanged = update_sphere

  z=cmd.createProperty(VC_REAL,'Z')
  z.Quantity = 'Distance'
  z.OnChanged = update_sphere

  # tcp_xs = cmd.createProperty(VC_REAL, 'TCP-X')
  # tcp_xs.Quantity ='Distance'
  # tcp_xs.Value = 0

  # tcp_ys = cmd.createProperty(VC_REAL, 'TCP-Y')
  # tcp_ys.Quantity ='Distance'
  # tcp_ys.Value = 0

  # tcp_zs = cmd.createProperty(VC_REAL, 'TCP-Z')
  # tcp_zs.Quantity ='Distance'
  # tcp_zs.Value = 0

  n_sphere = cmd.createProperty(VC_INTEGER, 'No. of Spheres')
  n_sphere.Value = 0   

  create_s = cmd.createProperty(VC_BUTTON, 'CREATE SPHERE')
  create_s.OnChanged = set

  add_sphere_button = cmd.createProperty(VC_BUTTON, 'ADD SPHERE DATA')
  add_sphere_button.OnChanged = add_sphere

  save_button_sphere = cmd.createProperty(VC_BUTTON, 'SAVE')
  save_button_sphere.OnChanged = savefile_sphere

  clear_sphere_button = cmd.createProperty(VC_BUTTON, 'CLEAR DATA')
  clear_sphere_button.OnChanged = clear_sphere_data

  rad_c = cmd.createProperty(VC_REAL, 'Radius ')
  rad_c.Quantity = 'Distance'
  rad_c.OnChanged = update_capsule

  length_c = cmd.createProperty(VC_REAL, 'Length')
  length_c.Quantity = 'Distance'
  length_c.OnChanged = update_capsule

  start_xc = cmd.createProperty(VC_REAL, 'Start Pose X')
  start_xc.Quantity = 'Distance'
  start_xc.OnChanged = update_capsule

  start_yc = cmd.createProperty(VC_REAL, 'Start Pose Y')
  start_yc.Quantity = 'Distance'
  start_yc.OnChanged = update_capsule

  start_zc = cmd.createProperty(VC_REAL, 'Start Pose Z')
  start_zc.Quantity = 'Distance'
  start_zc.OnChanged = update_capsule

  # end_xc = cmd.createProperty(VC_REAL, 'End Pose X')
  # end_xc.Quantity = 'Distance'
  # end_xc.OnChanged = update_capsule

  # end_yc = cmd.createProperty(VC_REAL, 'End Pose Y')
  # end_yc.Quantity = 'Distance'
  # end_yc.OnChanged = update_capsule

  # end_zc = cmd.createProperty(VC_REAL, 'End Pose Z')
  # end_zc.Quantity = 'Distance'
  # end_zc.OnChanged = update_capsule  

  n_capsule = cmd.createProperty(VC_INTEGER , 'No. of Capsules')
  n_capsule.Value = 0

  capsule_location = cmd.createProperty(VC_STRING, 'Capsule Location', VC_PROPERTY_STEP)
  capsule_location.StepValues = ['Axis-3', 'Flange']

  create_c = cmd.createProperty(VC_BUTTON, 'CREATE CAPSULE')
  create_c.OnChanged = create_capsule

  n_lozenge = cmd.createProperty(VC_INTEGER, 'No. of Lozenge')
  n_lozenge.Value = 0   

  # width = cmd.createProperty(VC_REAL,'Width')
  # width.Quantity = 'Distance'
  # height = cmd.createProperty(VC_REAL,'Height')
  # height.Quantity = 'Distance'
  # radius = cmd.createProperty(VC_REAL,'Radius')
  # radius.Quantity = 'Distance'

  create_l = cmd.createProperty(VC_BUTTON, 'CREATE LOZENGE')
  create_l.OnChanged = create_lozenge

  visible = cmd.createProperty(VC_BOOLEAN, 'Visible')
  visible.OnChanged = visibility

  executeInActionPanel()


def set(*args):

  for i in range(n_sphere.Value):

    tool_node = flange_frame.createNode(VC_COMPONENT, 'Tool Sphere')

    # tcp_x = tool_node.createProperty(VC_REAL,'TCP_X')
    # tcp_x.Value =tcp_xs.Value

    # tcp_y = tool_node.createProperty(VC_REAL,'TCP_Y')
    # tcp_y.Value = tcp_ys.Value

    # tcp_z = tool_node.createProperty(VC_REAL,'TCP_Z')
    # tcp_z.Value = tcp_zs.Value
    
    q1 = tool_node.createProperty(VC_REAL, 'q1')
    q2 = tool_node.createProperty(VC_REAL, 'q2')
    q3 = tool_node.createProperty(VC_REAL, 'q3')
    q4 = tool_node.createProperty(VC_REAL, 'q4')

    tool_node.Category = 'Safety Configuration'

    uri_ = "C:\Users\Su.Shinde\Documents\Visual Components\4.10\My Models" + tool_node.Name + ".vcmx"
    c = tool_node.PositionMatrix
    c.translateRel(x.Value,y.Value,z.Value)
    tool_node.PositionMatrix = c

    sphere = tool_node.RootFeature.createFeature(VC_SPHERE, 'Safety_Sphere')
    sphere.Radius = rad_s.Value
    sphere.Material = 'transp_yellow'
    tool_node.rebuild()
    app.render()

    try:
      tool_node.incrementRevision()
      tool_node.save(uri_)
    except ValueError: 
      print('No VCID for:' + tool_node.Name)
 
    


def update_sphere(args):

  if not 'Sphere' in comp.Name.split():
    print('Please select sphere and then select Tool Add-On. Ignore first time!')
    return

  sphere = comp.getFeature('Safety_Sphere')
  if not sphere:
    print('Create safety sphere')
    return

  c = flange_frame.PositionMatrix
  c.translateRel(x.Value,y.Value,z.Value)
  comp.PositionMatrix = c

  sphere.Radius = rad_s.Value
  sphere.Material = 'transp_yellow'

  comp.rebuild()
  app.render()


def add_sphere(args):

  comp_sphere = app.SelectionManager.getSelection(VC_SELECTION_COMPONENT)

  for i in comp_sphere:
    if 'Sphere' not in i.Name.split():
      print('Please select sphere to save')
      return
  
  sphere = comp_sphere[0].getFeature('Safety_Sphere')
  if not sphere:
    print('Create safety sphere')
    return

  axis_ = comp_sphere[0].Parent
  robo_name = axis_.Component

  line = '--------------------------------------------------------\n'
  line += 'Robot Name: ' + robo_name.Name + '\n'
  line += 'Safety Sphere {}:'.format(len(sphere_count))  + '\n'
  line += 'Radius= {}'.format(sphere.Radius) + '\n'
  line += 'Co-ordinates: X={}, Y={}, Z={}'.format(comp_sphere[0].PositionMatrix.P.X, comp_sphere[0].PositionMatrix.P.Y, comp_sphere[0].PositionMatrix.P.Z)  + '\n'
  line += 'TCP: X={}, Y={}, Z={}'.format(tcp_xs.Value, tcp_ys.Value, tcp_zs.Value)  + '\n'
  sphere_data_list.append(line)

  print('Saved Safety Sphere: {}'.format(len(sphere_count)))
  sphere_count.append(1)
  
  

def savefile_sphere(args):

  if not sphere_data_list:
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
      for entry in sphere_data_list:
          output.write(entry)

  print('Sphere entries saved to file.')


def clear_sphere_data(args):

  del sphere_data_list[:]
  print('Data cleared!')



def create_capsule(args):

  if capsule_location.Value == 'Axis-3':
    node = comp.findNode('Axis3')
    if not node:
      print("Axis 3 origin not found. Please select robot")
      return
  elif capsule_location.Value == 'Flange':
    node = comp.findNode('mountplate')
    if not node:
      print("Flange not found. Please select robot")
      return
  else:
    print('Select capsule location!')
    return


  for i in range(n_capsule.Value):

    tool_node = node.createNode(VC_COMPONENT, 'Tool Node Capsule')
    tool_node.Category = 'Safety Configuration'

    uri_ = "C:\Users\Su.Shinde\Documents\Visual Components\4.10\My Models" + tool_node.Name + ".vcmx"

    c = tool_node.PositionMatrix
    c.translateRel(start_xc.Value,start_yc.Value,start_zc.Value)
    tool_node.PositionMatrix = c

    bool_fea = tool_node.RootFeature.createFeature(VC_BOOLEAN, 'Tool Boolean')
    bool_fea.Operation = VC_BOOLEAN_UNION
    bool_fea.Material = 'transp_yellow'

    cylinder = bool_fea.createFeature(VC_CYLINDER, 'MyCylinder') 
  
    cylinder.Radius = rad_c.Value
    # height = ((start_xc.Value-end_xc.Value)**2+(start_yc.Value-end_yc.Value)**2+(start_zc.Value-end_zc.Value)**2)**0.5
    # cylinder.Height = height
    # alpha = math.acos((end_xc.Value-start_xc.Value)/height)  
    # alpha_d = math.degrees(alpha)
    # beta = math.acos((end_yc.Value-start_yc.Value)/height)  
    # beta_d = math.degrees(beta)
    # gamma = math.acos((end_zc.Value-start_zc.Value)/height)  
    # gamma_d = math.degrees(gamma)

    # print(alpha_d)
    # print(beta_d)
    # print(gamma_d)

    # mtx = cylinder.PositionMatrix
    # mtx.rotateRelX(alpha_d)
    # mtx.rotateRelY(beta_d)
    # mtx.rotateRelZ(gamma_d)
    # cylinder.PositionMatrix = mtx

    cylinder.Height = length_c.Value
    cylinder.rebuild()

    tool_transform = bool_fea.createFeature(VC_TRANSFORM, 'Tool Transform')

    sphere_1 = tool_transform.createFeature(VC_SPHERE, 'MySphere_1')

    sphere_1.Radius = rad_c.Value
    sphere_1.rebuild()

    sphere_2 = tool_transform.createFeature(VC_SPHERE, 'MySphere_2')

    mtx = sphere_2.PositionMatrix
    mtx.translateRel(0,0,length_c.Value)
    sphere_2.PositionMatrix = mtx

    sphere_2.Radius = rad_c.Value

    sphere_2.rebuild()
    tool_transform.rebuild()
    bool_fea.rebuild()
    tool_node.rebuild()

  app.render()
  sim.reset()

  try:
    tool_node.incrementRevision()
    tool_node.save(uri_)
  except ValueError: 
    print('No VCID for:' + tool_node.Name)


def update_capsule(args):

  if 'Capsule' not in comp.Name.split():
    print('Select Tool Sphere or select tool Add-On again')
    return

  if comp.Parent.Name == 'Axis3':
    c = comp.PositionMatrix
    h = comp.WorldPositionMatrix
  else:
    c = comp.PositionMatrix
    h = comp.WorldPositionMatrix

  cylinder = comp.getFeature('MyCylinder')
  cylinder.Radius = rad_c.Value
  cylinder.Height = length_c.Value
  cylinder.rebuild()

  sphere_1 = comp.getFeature('MySphere_1')

  sphere_1.Radius = rad_c.Value
  sphere_1.rebuild()

  sphere_2 =  comp.getFeature('MySphere_2')
  sphere_2.Radius = rad_c.Value
  vec = vcVector.new(0,0,length_c.Value)
  h.P = vec
  sphere_2.PositionMatrix = h

  # mtx = comp.PositionMatrix * sphere_2.PositionMatrix
  # print(mtx.P.X)
  # print(mtx.P.Y)
  # print(mtx.P.Z)

  sphere_2.rebuild()
  comp.rebuild()
  app.render()
  sim.reset()



# def update_capsule(args):

#   if 'Capsule' not in comp.Name.split():
#     print('Select Tool Sphere or select tool Add-On again')
#     return

#   if comp.Parent.Name == 'Axis3':
#     c = comp.PositionMatrix
#     h = comp.WorldPositionMatrix
  
#   else:
#     c = comp.PositionMatrix
#     h = comp.WorldPositionMatrix

#   vec = vcVector.new(start_xc.Value,start_yc.Value,start_zc.Value)
#   c.P = vec
#   comp.PositionMatrix = c

#   # c = comp.PositionMatrix
#   # c.translateRel(start_xc.Value,start_yc.Value,start_zc.Value)
#   # comp.PositionMatrix = c

#   cylinder = comp.getFeature('MyCylinder')
#   cylinder.Radius = rad_c.Value
#   height = ((start_xc.Value-end_xc.Value)**2+(start_yc.Value-end_yc.Value)**2+(start_zc.Value-end_zc.Value)**2)**0.5
#   cylinder.Height = height
#   alpha = math.acos((end_xc.Value-start_xc.Value)/height)  
#   alpha_d = math.degrees(alpha)
#   beta = math.acos((end_yc.Value-start_yc.Value)/height)  
#   beta_d = math.degrees(beta)
#   gamma = math.acos((end_zc.Value-start_zc.Value)/height)  
#   gamma_d = math.degrees(gamma)

#   print(alpha_d)
#   print(beta_d)
#   print(gamma_d)


#   mtx = cylinder.PositionMatrix
#   mtx.rotateRelX(alpha_d)
#   mtx.rotateRelY(beta_d)
#   mtx.rotateRelZ(gamma_d)
#   cylinder.PositionMatrix = mtx
#   cylinder.rebuild()

#   sphere_1 = comp.getFeature('MySphere_1')

#   sphere_1.Radius = rad_c.Value
#   sphere_1.rebuild()

#   sphere_2 =  comp.getFeature('MySphere_2')

#   # vec = vcVector.new(0,0,height)
#   # h.P = vec
#   # sphere_2.PositionMatrix = h

#   mtx.translateRel(0,0,height)
#   sphere_2.PositionMatrix = mtx

#   sphere_2.Radius = rad_c.Value
#   sphere_2.rebuild()
#   comp.rebuild()
#   app.render()
#   sim.reset()

    
 


def create_lozenge(args):


  axis_3_node = comp.findNode('Axis3')
  if not axis_3_node:
    print("Axis 3 origin not found. Please select robot")
    return

  node = axis_3_node.createNode(VC_COMPONENT, 'Lozenge')
  node.Category = 'Safety Configuration'

  script_ = node.findBehaviour('Lozenge Script')
  if not script_:
    script_ = node.createBehaviour(VC_SCRIPT, 'Lozenge Script')

  for i in range(n_lozenge.Value):

    script_.Script ='''
from vcScript import *

comp = getComponent()
app = getApplication()

#node = comp.findNode("Axis3")

dim = comp.createProperty(VC_STRING, 'LOZENGE')
dim.Value = 'Dimensions'
width = comp.createProperty(VC_INTEGER,'Width')
height = comp.createProperty(VC_INTEGER,'Height')
radius = comp.createProperty(VC_INTEGER,'Radius')

def RebuildGeometry(arg):
  oldTrans = comp.findFeature('PythonGeometry')
  if oldTrans : oldTrans.delete()

  transform = comp.RootFeature.createFeature(VC_TRANSFORM, 'PythonGeometry')
  transform.Expression = 'Rx(90).Rz(90)'
  bool = transform.createFeature(VC_BOOLEAN, 'MergeFeatures')
  bool.Operation = 1
  bool.Material = 'transp_yellow'

  #size of the block in the middle
  blockX = height.Value
  blockY = 2*radius.Value
  blockZ = width.Value

  tf_clone = bool.createFeature(VC_TRANSFORM, 'TransformClone')
  
  #Spheres
  sph_mirror1 = tf_clone.createFeature(VC_MIRROR, 'MirrorSphere1')
  sph_mirror1.Direction = 'Vector(-1,1,1)'
  sph_mirror2 = sph_mirror1.createFeature(VC_MIRROR, 'MirrorSphere2')
  sph_mirror2.Direction = 'Vector(1,1,-1)'
  tf_sphere = sph_mirror2.createFeature(VC_TRANSFORM, 'TransformSphere')
  tf_sphere.Expression = 'Tx(-' + str(blockX) + '/2).Tz(-' + str(blockZ) + '/2)'
  sphere = tf_sphere.createFeature(VC_SPHERE, 'Sphere')
  sphere.Radius = radius.Value
  sphere.Material = 'transp_yellow'
  
  #Cylinder 1
  lin_clone1 = tf_clone.createFeature(VC_LINEARCLONE , 'Linear Clone 1')
  lin_clone1.Count = 2
  lin_clone1.Direction = 'Vector(1,0,0)'
  lin_clone1.Step = height.Value
  tf_cyl1 = lin_clone1.createFeature(VC_TRANSFORM, 'TransformCylinder1')
  cylinder = tf_cyl1.createFeature(VC_CYLINDER, 'Cylinder 1')
  cylinder.Radius = radius.Value
  cylinder.Height = width.Value
  cylinder.Material = 'transp_yellow'
  tf_cyl1.Expression = 'Tx(-' + str(blockX) + '/2).Tz(-' + str(blockZ) + '/2)'
  
  #Cylinder 2
  lin_clone2 = tf_clone.createFeature(VC_LINEARCLONE , 'Linear Clone 2')
  lin_clone2.Count = 2
  lin_clone2.Direction = 'Vector(0,0,1)'
  lin_clone2.Step = width.Value
  tf_cyl2 = lin_clone2.createFeature(VC_TRANSFORM, 'TransformCylinder2')
  cylinder = tf_cyl2.createFeature(VC_CYLINDER, 'Cylinder 2')
  cylinder.Radius = radius.Value
  cylinder.Height = height.Value
  cylinder.Material = 'transp_yellow'
  tf_cyl2.Expression = 'Tx(-' + str(blockX) + '/2).Tz(-' + str(blockZ) + '/2).Ry(90)'
  
  #Block
  tf_block = bool.createFeature(VC_TRANSFORM, 'TransformBlock')
  block = tf_block.createFeature(VC_BLOCK, 'Block')
  block.Material = 'transp_yellow'
  block.Length = blockX
  block.Width = blockY
  block.Height = blockZ
  tf_block.Expression = 'Tx(-' + str(blockX) + '/2).Ty(-' + str(radius.Value) + ').Tz(-' + str(blockZ) + '/2)'


  #node.rebuild()
  comp.rebuild()

width = comp.getProperty('Width')
height = comp.getProperty('Height')
radius = comp.getProperty('Radius')
width.OnChanged = RebuildGeometry
height.OnChanged = RebuildGeometry
radius.OnChanged = RebuildGeometry


'''

  axis_3_node.rebuild()
  app.render()
  sim.reset()




def visibility(args):

  axis_3_node = comp.findNode('Axis3')
  lozenge_visible = axis_3_node.findFeature('MergeFeatures')

  if lozenge_visible:
    if visible.Value: 
      lozenge_visible.Visible = True
    else:
      lozenge_visible.Visible = False 
    axis_3_node.rebuild()
    app.render()
    
  nodes = flange_frame.Children
  if nodes:
    for node in nodes:
    
      if visible.Value:
        node.Visible = True

      else:
        node.Visible = False
    
      node.rebuild()
  app.render()



