from vcCommand import *


cmd = getCommand()


def OnStart():
 
  global customer_int, us2_con, op_safety

  customer_int = cmd.createProperty(VC_STRING, 'Customer Interface', VC_PROPERTY_STEP)
  customer_int.StepValues = [ '','Automatic', 'Discrete' , 'PROFIsafe']

  us2_con = cmd.createProperty(VC_STRING, 'US2 Contactor', VC_PROPERTY_STEP)
  us2_con.StepValues = ['','Deactivated', 'External PLC' , 'KRC']

  op_safety = cmd.createProperty(VC_STRING, 'Operator Safety Acknowledgement', VC_PROPERTY_STEP)
  op_safety.StepValues = ['','External Unit', 'Acknowledgement Button' ]


  executeInActionPanel()