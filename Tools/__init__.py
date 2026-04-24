from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdTool', 'Text', 'Tool')

def OnStart():
  cmd = loadCommand('cmdTool', getApplicationPath() + 'Tool.py')
  iconuri = getCommandPath()+ 'Tool_sym.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Tool', -1, 'cmdTool',iconuri)