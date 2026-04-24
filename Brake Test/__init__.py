from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdbrake', 'Text', 'Brake Test')


def OnStart():
  cmd = loadCommand('cmdbrake', getApplicationPath() + 'Brake_Test.py')
  iconuri = getCommandPath() + 'Brake_Test.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Brake_Test', -1, 'cmdbrake', iconuri) 