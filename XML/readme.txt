Here's a code snippet on how to call the command through the COM using VBA:


  Dim app As IvcApplication
  Set app = New vc3DCreate.vcc3DCreate
  Dim cmd As IvcCommand
  Set cmd = app.getCommand("ReadXML")
  cmd.setProperty "FileName", "C:\Testing\tt.xml"
  cmd.Execute