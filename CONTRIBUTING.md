# Contributing

Thank you for your interest in contributing to the VC Safety Configuration AddOns!

## Requirements

- Visual Components 4.10
- Python 2 (as bundled with VC 4.10)
- KUKA.Sim AddOn **disabled**

## Adding a New AddOn

Each AddOn follows this structure:

```
MyNewAddOn/
├── __init__.py        # Registers the command and ribbon menu item
├── MyNewAddOn.py      # Command logic (OnStart + callbacks)
└── MyNewAddOn.svg     # Icon shown in the ribbon (optional)
```

### `__init__.py` template

```python
from vcApplication import *

localize = findCommand('netCommand')
localize.execute('SetLocalizationCommand', 'English', 'Python', 'cmdMyNew', 'Text', 'My New AddOn')

def OnStart():
    cmd = loadCommand('cmdMyNew', getApplicationPath() + 'MyNewAddOn.py')
    iconuri = getCommandPath() + 'MyNewAddOn.svg'
    addMenuItem('VcTabHome/Safety Configuration', 'MyNewAddOn', -1, 'cmdMyNew', iconuri)
```

### `MyNewAddOn.py` template

```python
from vcCommand import *

cmd = getCommand()
app = getApplication()

def OnStart():
    # Create properties, bind callbacks, call executeInActionPanel()
    executeInActionPanel()
```

## Code Style

- Python 2 only — no f-strings, no `print()` function syntax, no `super()` without args
- Use `print 'message'` style
- Keep all global state in module-level variables declared in `OnStart`
- Test in VC 4.10 before submitting a PR
