from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdCellconfig', 'Text', 'Cell Configuration')

def OnStart():
  cmd = loadCommand('cmdCellconfig', getApplicationPath() + 'Cell_Configuration.py')
  iconuri=getCommandPath()+ 'Cell_Configuration.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Cell Configuration', -1, 'cmdCellconfig',iconuri)