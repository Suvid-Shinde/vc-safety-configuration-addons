from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdCommuPara', 'Text', 'Communication Parameters')


def OnStart():
  cmd = loadCommand('cmdCommuPara', getApplicationPath() + 'Communication_Parameters.py')
  iconuri = getCommandPath() + 'Communication_Parameters.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Communication_Parameters', -1, 'cmdCommuPara', iconuri)  

