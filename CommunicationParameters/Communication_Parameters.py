from vcCommand import *

cmd = getCommand()
app = getApplication()

def OnStart():

    global profi_safe, ether_safe, safety_id


    safety_id = cmd.createProperty(VC_EXPRESSION, 'Safety ID')

    profi_safe = cmd.createProperty(VC_INTEGER, 'Profinet Safety ID')

    ether_safe = cmd.createProperty(VC_INTEGER, 'EtherCAT Safety ID')

    executeInActionPanel()
