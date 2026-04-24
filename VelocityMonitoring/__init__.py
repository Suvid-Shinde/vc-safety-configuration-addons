from vcApplication import *


localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdSetRobotSpeeds', 'Text', 'Velocity Monitoring')

def OnStart():
  cmd = loadCommand('cmdSetRobotSpeeds', getApplicationPath() + 'SetRobotSpeeds.py')
  iconuri=getCommandPath()+ 'speed_logo.svg'
  addMenuItem('VcTabHome/Safety Configuration', 'Set Robot Speeds', -1, 'cmdSetRobotSpeeds',iconuri)