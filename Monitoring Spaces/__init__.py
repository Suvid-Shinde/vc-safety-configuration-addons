from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdMonSpace', 'Text', 'Space Monitoring')


def OnStart():
  cmd = loadCommand('cmdMonSpace', getApplicationPath() + 'Monitoring_Spaces.py')
  iconuri=getCommandPath()+ 'Monitoring_Spaces.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Spaces', -1, 'cmdMonSpace',iconuri)

