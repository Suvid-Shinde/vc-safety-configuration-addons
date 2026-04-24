from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdHardwareOp', 'Text', 'Hardware Options')


def OnStart():
  cmd = loadCommand('cmdHardwareOp', getApplicationPath() + 'Hardware_Options.py')
  iconuri = getCommandPath() + 'Hardware_Options.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Hardware_Options', -1, 'cmdHardwareOp',iconuri)