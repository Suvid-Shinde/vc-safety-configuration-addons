from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdAxisMon', 'Text', 'Axis Monitoring')


def OnStart():
  cmd = loadCommand('cmdAxisMon', getApplicationPath() + 'Axis_Monitoring.py')
  iconuri = getCommandPath() + 'Axis_Monitoring.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Axis_Monitoring', -1, 'cmdAxisMon', iconuri)  

