from vcCommand import *
import os.path
import xml.etree.ElementTree as xml
import vcVector 

app = getApplication()
cmd = getCommand()
sim = getSimulation()


def OnStart():

    global save_button, tcp_x, tcp_y, tcp_z, elbowoffset_x, elbowoffset_y, elbowoffset_z, cur_robot, start_speed_offset

    l = []
    comps = app.Components
    for i in comps:
      l.append(i.BOMname)

    cur_robot = cmd.createProperty(VC_STRING, 'Current Robot: ', VC_PROPERTY_STEP)
    cur_robot.StepValues = l

    tcp_x = cmd.createProperty(VC_REAL, 'TCP:X')
    tcp_x.Quantity = 'Distance'
    tcp_x.Value = 0

    tcp_y = cmd.createProperty(VC_REAL, 'TCP:Y')
    tcp_y.Quantity = 'Distance'
    tcp_y.Value = 0

    tcp_z = cmd.createProperty(VC_REAL, 'TCP:Z')
    tcp_z.Quantity = 'Distance'
    tcp_z.Value = 0

    elbowoffset_x = cmd.createProperty(VC_REAL, 'Elbow-Offset:X')
    elbowoffset_x.Quantity = 'Distance'
    elbowoffset_x.Value = 0

    elbowoffset_y = cmd.createProperty(VC_REAL, 'Elbow-Offset:Y')
    elbowoffset_y.Quantity = 'Distance'
    elbowoffset_y.Value = 0

    elbowoffset_z = cmd.createProperty(VC_REAL, 'Elbow-Offset:Z')
    elbowoffset_z.Quantity = 'Distance'
    elbowoffset_z.Value = 0

    start_speed_offset = cmd.createProperty(VC_REAL, 'Start Speed Offset')
    start_speed_offset.Value = 0

    save_button = cmd.createProperty(VC_BUTTON, 'SAVE FILE')
    save_button.OnChanged = state1    

    executeInActionPanel()



def state1(*args):

    save = app.findCommand("dialogSaveFile")
    uri = ""
    ok = True
    filter = "XML model file (*.xml)|*.xml"
    save.execute(uri,ok,filter,'Choose File to save model to')
    if not save.Param_2:
        print("No file selected, aborting command.")
        return
    uri = save.Param_1
    filename = uri[8:len(uri)]
    safety_config = xml.Element('SimplifiedSafetyConfiguration')
    safety_config.attrib['xmlns:xs'] = 'http://www.w3.org/2001/XMLSchema-instance'
    safety_config.attrib['xmlns'] = 'urn:abb-robotics-simplified-safety-controller-configuration'
    safety_config.attrib['version'] = '1.0'

    drive_module = xml.Element('DriveModuleConfiguration')
    drive_module.attrib['DriveModuleId'] = '1'
    safety_config.append(drive_module)
    
    n_sphere = 1
    n_cell = 1

    tool = xml.Element("Tool")
    drive_module.append(tool)
    
    tool.attrib['id'] = '1'
    n_sphere += 1

    tcp = xml.Element('TCP')
    tcp.attrib['x'] = ('%f' % float(tcp_x.Value))
    tcp.attrib['y'] = ('%f' % float(tcp_y.Value))
    tcp.attrib['z'] = ('%f' % float(tcp_z.Value))
    tool.append(tcp)

    tool_orientation = xml.Element('ToolOrientation')
    tool.append(tool_orientation)

    for tool_ in app.Components:

      if tool_.Category == 'Robot Tools':
        tool.attrib['name'] = tool_.Name 

        tool_pos =  tool_.PositionMatrix
        q_ = tool_pos.getQuaternion()
        tool_orientation.attrib['q1'] = str(q_.X)
        tool_orientation.attrib['q2'] = str(q_.Y)
        tool_orientation.attrib['q3'] = str(q_.Z)
        tool_orientation.attrib['q4'] = str(q_.W)

    for c in app.Components:

      if cur_robot.Value and c.BOMname == cur_robot.Value:

        robo = c

        robot = xml.Element('Robot')
        drive_module.append(robot)

        robot.attrib['name'] = str(cur_robot.Value)
        robot.attrib['startSpeedOffset'] = ('%f' % float(start_speed_offset.Value))
        
        baseframe = xml.Element("Baseframe")
        robot.append(baseframe)

        translation = xml.Element("Translation")
        baseframe.append(translation)

        root =  robo.WorldPositionMatrix
        translation.attrib['x'] = str(root.P.X)
        translation.attrib['y'] = str(root.P.Y)
        translation.attrib['z'] = str(root.P.Z)

        quaternion = xml.Element('Quaternion')
        baseframe.append(quaternion) 

        q = root.getQuaternion()
        quaternion.attrib['q1'] = str(q.X)
        quaternion.attrib['q2'] = str(q.Y)
        quaternion.attrib['q3'] = str(q.Z)
        quaternion.attrib['q4'] = str(q.W)

        elbow_offset = xml.Element('ElbowOffset')
        robot.append(elbow_offset)

        elbow_offset.attrib['x'] = ('%f' % float(elbowoffset_x.Value))
        elbow_offset.attrib['y'] = ('%f' % float(elbowoffset_y.Value))
        elbow_offset.attrib['z'] = ('%f' % float(elbowoffset_z.Value))

        for i in app.Components:
          if 'Capsule' in i.Name.split():
            sphere = i.findFeature('MySphere_1')
            sphere_2 = i.findFeature('MySphere_2')
            if i.Parent.Name == 'Axis3':
              upper_geo = xml.Element('UpperArmGeometry')
              robot.append(upper_geo)
              upper_geo.attrib['name'] = 'Axis-3'
              upper_geo.attrib['xs:type'] = "Capsule"
              upper_geo.attrib['radius'] = ('%f' % float(sphere.Radius))
              start = xml.Element('Start')
              upper_geo.append(start)
              end = xml.Element('End')
              upper_geo.append(end)

            else:
              tool_geo = xml.Element('ToolGeometry')
              tool_geo.attrib['xs:type'] = "Capsule"
              tool_geo.attrib['name'] = c.Parent.Name
              tool_geo.attrib['radius'] = ('%f' % float(sphere.Radius))
              tool.append(tool_geo)
              start = xml.Element('Start')
              tool_geo.append(start)
              end = xml.Element('End')
              tool_geo.append(end)

            start.attrib['x'] = ('%f' % float(i.PositionMatrix.P.X))
            start.attrib['y'] = ('%f' % float(i.PositionMatrix.P.Y))
            start.attrib['z'] = ('%f' % float(i.PositionMatrix.P.Z))

            mtx = i.PositionMatrix * sphere_2.PositionMatrix

            end.attrib['x'] = ('%f' % float(mtx.P.X))
            end.attrib['y'] = ('%f' % float(mtx.P.Y))
            end.attrib['z'] = ('%f' % float(mtx.P.Z))

          elif 'Lozenge' in i.Name.split():

            upper_geo = xml.Element('UpperArmGeometry')
            robot.append(upper_geo)
            upper_geo.attrib['name'] = 'Axis-3'
            upper_geo.attrib['radius'] = ('%f' % float(i.Radius))
            upper_geo.attrib['xs:type'] = "Lozenge"
            upper_geo.attrib['width'] = ('%f' % float(i.Width))
            upper_geo.attrib['height'] = ('%f' % float(i.Height))

            pose = xml.Element('Pose')
            upper_geo.append(pose)

            translation_ = xml.Element('Translation')
            pose.append(translation_)

            translation_.attrib['x'] = ('%f' % float(i.PositionMatrix.P.X))
            translation_.attrib['y'] = ('%f' % float(i.PositionMatrix.P.Y))
            translation_.attrib['z'] = ('%f' % float(i.PositionMatrix.P.Z))

            quaternion_ = xml.Element('Quaternion')
            pose.append(quaternion_)

            pos = i.PositionMatrix
            quat = pos.getQuaternion()
            quaternion_.attrib['q1'] = str(quat.X)
            quaternion_.attrib['q2'] = str(quat.Y)
            quaternion_.attrib['q3'] = str(quat.Z)
            quaternion_.attrib['q4'] = str(quat.W)

      if 'Sphere' in c.Name.split():
        sphere = c.findFeature("Safety_Sphere")

        tool_geo = xml.Element('ToolGeometry')
        tool_geo.attrib['xs:type'] = "Sphere"
        tool_geo.attrib['name'] = c.Parent.Name
        tool_geo.attrib['radius'] = ('%f' % float(sphere.Radius))
        tool.append(tool_geo)

        center = xml.Element('Center')
        tool_geo.append(center)
        center.attrib['x'] = ('%f' % c.PositionMatrix.P.X)
        center.attrib['y'] = ('%f' % c.PositionMatrix.P.Y)
        center.attrib['z'] = ('%f' % c.PositionMatrix.P.Z)

      if 'Cell' in c.Name.split():

        safezone = xml.Element('SafeZone')
        drive_module.append(safezone)

        safezone.attrib['id'] = str(n_cell)
        n_cell += 1

        safezone.attrib['name'] = 'Cell-Configuration'
        safezone.attrib['top'] = ('%f' % c.Z_max)
        safezone.attrib['bottom'] = ('%f' % c.Z_min)
        safezone.attrib['speedLimitPriority'] = "BASE"
        
        for i in range(1,c.Corners + 1):
         
          point = xml.Element('Point')
          safezone.append(point)
          x = c.getProperty('X_%d' %i)
          y = c.getProperty('Y_%d' %i)
          point.attrib['x'] = ('%f' %x.Value)
          point.attrib['y'] = ('%f' %y.Value)

    file = open(filename, 'w')
    xml_indent(safety_config, 0)
    xml.ElementTree(safety_config).write(file)
    file.close()
    print('Done')


def xml_indent(elem, level=0):
  i = "\n" + level*"  "
  if len(elem):
    if not elem.text or not elem.text.strip():
      elem.text = i + "  "
    if not elem.tail or not elem.tail.strip():
      elem.tail = i
    for elem in elem:
      xml_indent(elem, level+1)
    if not elem.tail or not elem.tail.strip():
      elem.tail = i
  else:
    if level and (not elem.tail or not elem.tail.strip()):
      elem.tail = i


# addState(state1)