from vcCommand import *
import os.path
import xml.etree.ElementTree as xml
import re

app = getApplication()
cmd = getCommand()
sim = getSimulation()

def strip_namespace(tag):
    """Remove namespace {urn:...} from XML tags"""
    return re.sub(r'\{.*\}', '', tag)

def state1():
    
    opencmd = app.findCommand("dialogOpen")
    uri = ""
    ok = True
    filter = "Model File (*.xml)|*.xml"
    opencmd.execute(uri, ok, filter)
    if not opencmd.Param_2:
        print "No file selected for importing, aborting command"
        return
    uri = opencmd.Param_1
    filename = uri[8:len(uri)]

    print "Selected file:", str(filename)

    try:
        tree = xml.parse(filename)
        root = tree.getroot()

        savecmd = app.findCommand("dialogSaveFile")
        uri = ""
        bool_path = True
        filefilter = 'Text file (*.txt)|*.txt'
        savecmd.execute(uri, bool_path, filefilter, 'Save the file')
        if not savecmd.Param_2:
            print "No file selected, aborting command."
            return
        uri = savecmd.Param_1
        fileuri = uri[8:]

        with open(fileuri, 'w') as txt_file:

            def extract_text(element, level=0):
                indent = "  " * level
                tag = strip_namespace(element.tag)

                # If element has attributes, write them
                if element.attrib:
                    txt_file.write(indent + tag + "\n")
                    for key, value in element.attrib.items():
                        txt_file.write(indent + "  " + key + " = " + value + "\n")

                # If element has children
                if len(element) > 0:
                    if not element.attrib:  # write tag only if no attributes already written
                        txt_file.write(indent + tag + "\n")
                    for child in element:
                        extract_text(child, level + 1)
                else:
                    # Text-only element → print tag = value
                    if element.text and element.text.strip():
                        txt_file.write(indent + tag + " = " + element.text.strip() + "\n")
                    else:
                        txt_file.write(indent + tag + "\n")

            extract_text(root)

        print "XML content has been written to txt"

    except Exception as e:
        print "An error occurred while processing the XML file:", str(e)

addState(state1)
