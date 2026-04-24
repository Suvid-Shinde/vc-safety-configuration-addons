from vcApplication import *


# localize = findCommand('netCommand')
# localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdtxt', 'Text', 'xml_to_txt')

def OnStart():
  cmd = loadCommand('XmltoTxt', getApplicationPath() + 'txt_converter.py')
#   prop = cmd.createProperty( VC_STRING, 'FileName')
#   prop.IsVisible = True
  addMenuItem('VcTabHome/Safety Configuration', 'XmltoTxt', -1, 'XmltoTxt')