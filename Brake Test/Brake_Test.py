from vcCommand import *
import os.path

cmd = getCommand()
app = getApplication()

robot_data_list = []

def OnStart():

    global cur_robot, comps, save_button, axes, cycle_time , add_comp


    l = []
    comps = app.Components
    for i in comps:
        if i.Category == 'Robots':
            l.append(i.BOMname)

    cur_robot = cmd.createProperty(VC_STRING, 'Current Robot: ', VC_PROPERTY_STEP)
    cur_robot.StepValues = l

    cycle_time = cmd.createProperty(VC_INTEGER, 'Cycle Time')

    axes = cmd.createProperty(VC_STRING, 'Axes for brake test')
    axes.Value = 'Current'

    for i in range(1, 7):
        cmd.createProperty(VC_BOOLEAN, 'A%i'%i)

    add_comp = cmd.createProperty(VC_BUTTON, 'Add_comp')
    add_comp.OnChanged = add_component

    save_button = cmd.createProperty(VC_BUTTON, 'Save')
    save_button.OnChanged = savefile    

    executeInActionPanel()


def add_component(args):

    
    line = '------------------------------\n'
    line += 'Robot Name: ' + cur_robot.Value + '\n'
    line += 'Cycle Time: ' + str(cycle_time.Value) + '\n'
    line += 'Axes for Brake Test: ' + axes.Value + '\n'   
    for i in range(1, 7):
        axis = getProperty('A%i' %i)
        line +='A%i' %i +': '
        if axis.Value:
            line += 'Selected' + '\n'
        else:
            line += '' + '\n'
    
    # Add to global list
    robot_data_list.append(line)
    print('Robot '+ str(cur_robot.Value) + ' added to list.')


def savefile(args):

    if not robot_data_list:
        print("No data to save.")
        return

    savecmd = app.findCommand("dialogSaveFile")
    uri = ""
    bool_path = True
    filefilter = 'Text file (*.txt)|*.txt'
    savecmd.execute(uri, bool_path, filefilter, 'Save the file')
    if not savecmd.Param_2:
        print("No file selected, aborting command.")
        return     
    uri = savecmd.Param_1
    fileuri = uri[8:]

    with open(fileuri, 'w') as output:
        for entry in robot_data_list:
            output.write(entry)

        print(str(len(robot_data_list)) + 'robot entries saved to file.')

    
    robot_data_list = []





    

