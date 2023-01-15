# About Labels
Victim scan and its automatic attack tool work using label in code. 
Label are line in code that have a name and that victim-scan will try to analyze for way to detect them using cache timing. 

The labels will be used to create breakpoint in code with specific properties according to their types.

# label.csv
The label are stored in the CSV file.
They are stored like that:

    type;name;pos;length;info;

Where:

* *type* is the type of the label as a number
* *name* of the label (this can have a meaning for info labels)
* *pos* is a position in the victim code (`file.cpp:line`)
* *length* is the length of the breakpoint (to avoid multiple trigger)
* *info* are the other variables that the breakpoint should save when hit.


## Label type
|code|type|definition|   |
|---|---|---|---|
|0|Normal label||
|1|Information||
|2|Global Start/end|Global start if named `start`, global end if named `end`.|
|3|Special Label||
|4|Zone Entry||
|5|Zone Exit||
|6|Marked Entry|all the following are working together to only mark when entering a certain part of the code|
|7|Marked Exit|mark when exit a certain part of the code|
|8|Quiet Entry|Enter a Marked sector silently|
|9|Quiet Exit||