from vcApplication import *

def OnStart():
  cmduri = getApplicationPath() + 'writer_abb.py'
  cmd = loadCommand("WriteXML-ABB",cmduri)
  prop = cmd.createProperty( VC_STRING, 'FileName')
  prop.IsVisible = True

  addMenuItem('VcTabHome/Safety Configuration', "WriteXML-ABB", -1, "WriteXML-ABB")
  #createMenuItem( "Write Model to a XML File", -1, cmd)