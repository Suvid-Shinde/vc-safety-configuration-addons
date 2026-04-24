# Visual Components — Robot Safety Configuration AddOns

A collection of Python-based AddOns for **Visual Components (VC)** that enable comprehensive safety configuration of industrial robots directly from the VC ribbon interface.

> ⚠️ **Compatibility:** Python 2 API · Visual Components up to version **4.10**  
> ⚠️ **Requirement:** The **KUKA.Sim AddOn must be disabled** before using these AddOns.

---

## 📋 Table of Contents

- [AddOns Overview](#addons-overview)
- [Installation](#installation)
- [AddOn Details](#addon-details)
- [XML Integration](#xml-integration)
- [Known Limitations](#known-limitations)
- [Contributing](#contributing)

---

## AddOns Overview

| AddOn | Ribbon Label | Description |
|---|---|---|
| [Axis Monitoring](#axis-monitoring) | Axis Monitoring | Monitor braking time, tolerance, and velocity reduction per axis |
| [Brake Test](#brake-test) | Brake Test | Configure and export brake test parameters for robot axes |
| [Cell Configuration](#cell-configuration) | Cell Configuration | Define polygonal safety cell boundaries with collision detection |
| [Communication Parameters](#communication-parameters) | Communication Parameters | Set Safety ID, PROFIsafe ID, and EtherCAT Safety ID |
| [Hardware Options](#hardware-options) | Hardware Options | Configure customer interface, US2 contactor, and operator safety acknowledgement |
| [Monitoring Spaces](#monitoring-spaces) | Spaces | Create 3D restricting boxes around the robot workspace |
| [Tools](#tools) | Tool | Safety tool configuration and management |
| [Velocity Monitoring](#velocity-monitoring) | Velocity Monitoring | Enforce and monitor maximum Cartesian speed limits |
| [XML Reader/Writer](#xml-readerwriter) | ReadXML / WriteXML | Read and write safety configuration XML files |
| [XML Writer ABB](#xml-writer-abb) | WriteXML-ABB | Export safety configuration in ABB-compatible XML format |
| [XML to TXT Converter](#xml-to-txt-converter) | XmltoTxt | Convert XML safety configuration files to plain text |

---

## Installation

1. **Clone or download** this repository.

2. **Copy all AddOn folders** to your Visual Components Python 2 commands directory:

   ```
   C:\Users\<Your_Account>\Documents\Visual Components\4.10\My Commands\Python 2\
   ```

   Your final directory should look like this:

   ```
   Python 2\
   ├── Axis Monitoring\
   ├── Brake Test\
   ├── CellConfiguration\
   ├── CommunicationParameters\
   ├── HardwareOptions\
   ├── Monitoring Spaces\
   ├── Tools\
   ├── VelocityMonitoring\
   ├── XML\
   ├── XML-Safety_Configuration-ABB\
   └── Xmltotxt\
   ```

3. **Disable the KUKA.Sim AddOn** in Visual Components before loading these AddOns (File → Options → Add-Ons).

4. **Launch Visual Components.** All AddOns will appear in the **Home Tab → Safety Configuration** section of the ribbon.

---

## AddOn Details

### Axis Monitoring

**Folder:** `Axis Monitoring/`  
**Files:** `__init__.py`, `Axis_Monitoring.py`, `Axis_Monitoring.svg`

Monitors safety-relevant axis parameters for a selected robot:
- Braking time
- Joint tolerance
- Reduced velocity (`v_red`)

**Usage:** Select a robot in the viewport, then click **Axis Monitoring** in the ribbon. The robot must be of category `Robots` or have an active teach context.

---

### Brake Test

**Folder:** `Brake Test/`  
**Files:** `__init__.py`, `Brake_Test.py`, `Brake_Test.svg`

Configures and exports brake test data:
- Select the target robot from a dropdown
- Set cycle time and axes to test (A1–A6)
- Add multiple robots to a list
- Save all entries to a `.txt` file

**Usage:** Click **Brake Test** in the ribbon. Fill in the parameters and click **Add_comp** for each robot, then **Save**.

---

### Cell Configuration

**Folder:** `CellConfiguration/`  
**Files:** `__init__.py`, `Cell_Configuration.py`, `Cell_Configuration.svg`

Defines a configurable polygonal safety cell boundary around the robot:
- Select 3–8 corner polygon shape
- Set Z_min and Z_max height limits
- Activates real-time collision detection between robot tool and cell boundary
- Toggle cell visibility
- Export cell configuration data to `.txt`

**Usage:** Select a robot, click **Cell Configuration**, configure the polygon shape and Z limits, click **Create**, then **Activate**.

---

### Communication Parameters

**Folder:** `CommunicationParameters/`  
**Files:** `__init__.py`, `Communication_Parameters.py`, `Communication_Parameters.svg`

Sets communication safety identifiers:
- Safety ID (expression-based)
- Profinet Safety ID (integer)
- EtherCAT Safety ID (integer)

**Usage:** Click **Communication Parameters** in the ribbon and fill in the fields in the Action Panel.

---

### Hardware Options

**Folder:** `HardwareOptions/`  
**Files:** `__init__.py`, `Hardware_Options.py`, `Hardware_Options.svg`

Configures hardware safety options:
- **Customer Interface:** Automatic / Discrete / PROFIsafe
- **US2 Contactor:** Deactivated / External PLC / KRC
- **Operator Safety Acknowledgement:** External Unit / Acknowledgement Button

**Usage:** Click **Hardware Options** in the ribbon and select from the dropdown menus.

---

### Monitoring Spaces

**Folder:** `Monitoring Spaces/`  
**Files:** `__init__.py`, `Monitoring_Spaces.py`, `Monitoring_Spaces.svg`

Creates 3D restricting box volumes around the robot workspace:
- Define box dimensions (Length × Width × Height)
- Spawn the box as a child component attached to the robot
- Activate runtime collision detection between the robot tool and restricting boxes
- Print box world coordinates and dimensions
- Add multiple box entries to a list and export to `.txt`

**Usage:** Select a robot, click **Spaces**, set dimensions, click **Create**, then **Activate**.

---

### Tools

**Folder:** `Tools/`  
**Files:** `__init__.py`, `Tool.py`, `Tool_sym.svg`

Full-featured tool safety configuration AddOn. Manages tool definitions relevant to the robot safety configuration.

**Usage:** Click **Tool** in the ribbon.

---

### Velocity Monitoring

**Folder:** `VelocityMonitoring/`  
**Files:** `__init__.py`, `SetRobotSpeeds.py`, `speed_logo.svg`

Enforces a maximum Cartesian speed limit across all (or selected) robots:
- Toggle between all robots / selected robots only
- Set `Max_CartesianSpeed` threshold
- Scans all linear motion statements in robot programs and alerts if any exceed the limit

**Usage:** Click **Velocity Monitoring** in the ribbon, set the max speed, and click **Set**.

---

### XML Reader/Writer

**Folder:** `XML/`  
**Files:** `__init__.py`, `reader.py`, `writer.py`, `machinetending_sample.xml`, `readme.txt`

Reads and writes safety configuration XML files within Visual Components.

**VBA COM usage (calling via automation):**
```vb
Dim app As IvcApplication
Set app = New vc3DCreate.vcc3DCreate
Dim cmd As IvcCommand
Set cmd = app.getCommand("ReadXML")
cmd.setProperty "FileName", "C:\Testing\tt.xml"
cmd.Execute
```

A sample XML file (`machinetending_sample.xml`) is included for reference.

---

### XML Writer ABB

**Folder:** `XML-Safety_Configuration-ABB/`  
**Files:** `__init__.py`, `writer_abb.py`

Exports the safety configuration in ABB robot controller-compatible XML format.

**Usage:** Click **WriteXML-ABB** from the Safety Configuration ribbon section and specify the output file path.

---

### XML to TXT Converter

**Folder:** `Xmltotxt/`  
**Files:** `__init__.py`, `txt_converter.py`

Converts an existing XML safety configuration file to a human-readable plain text format.

**Usage:** Click **XmltoTxt** in the Safety Configuration ribbon section.

---

## Known Limitations

- These AddOns are written for **Python 2** as used by Visual Components up to version 4.10. They are **not compatible** with Python 3 or VC versions above 4.10.
- The **KUKA.Sim AddOn must be disabled** for these AddOns to function correctly.
- Some file-save paths in `Monitoring_Spaces.py` and `Cell_Configuration.py` contain hardcoded user paths — update these to your local path before use:
  ```python
  # Change this line in Monitoring_Spaces.py and Cell_Configuration.py:
  uri_ = "C:\\Users\\Su.Shinde\\Documents\\Visual Components\\4.10\\My Models\\" + ...
  ```

---

## Contributing

Pull requests are welcome. For major changes, please open an issue first.

When contributing:
- Keep all code Python 2 compatible
- Test in Visual Components 4.10 before submitting
- Follow the existing `__init__.py` + main script pattern for new AddOns

---

## License

MIT License — see [LICENSE](LICENSE) for details.
