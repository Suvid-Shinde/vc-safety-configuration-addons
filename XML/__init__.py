from vcApplication import *

def OnStart():
  cmduri = getApplicationPath() + 'reader.py'
  cmd = loadCommand("ReadXML",cmduri)
  prop = cmd.createProperty( VC_STRING, 'FileName')
  prop.IsVisible = True
  addMenuItem('VcTabHome/XML', "ReadXML", -1, "ReadXML")
  #createMenuItem( "Read Model from a XML File", -1, cmd)

  cmduri = getApplicationPath() + 'writer.py'
  cmd = loadCommand("WriteXML",cmduri)
  addMenuItem('VcTabHome/XML', "WriteXML", -1, "WriteXML")
  #createMenuItem( "Write Model to a XML File", -1, cmd)
