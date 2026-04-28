# CTC100 remote programming and command reference

Source: Stanford Research Systems **CTC100 User Manual**, manual pages **79–117** (PDF pages **91–129** in the supplied PDF).

This file is a cleaned markdown transcription of the relevant manual section.

## Table of contents
- [Remote programming](#remote-programming)
- [Remote instructions](#remote-instructions)


<!-- PDF page 91 | manual page 79 -->

# Remote programming

The CTC100 can be remotely controlled over RS-232, USB, Ethernet, and the optional GPIB port. All of these ports are always enabled and accept the same commands. In addition, the front panel controls are always enabled. To control the CTC100 remotely, you transmit lines of ASCII text to one of its ports. No action is taken until one of the following end-of-line characters is received:

• a linefeed (decimal 10 = hex A = ‘\n’), or
• a carriage return (decimal 13 = hex D = ‘\r’) followed by a linefeed (decimal 10 = hex A
```text
= ‘\n’).
```

The CTC100’s replies always end with a carriage return followed by a linefeed. Each line of text sent to the CTC100 is treated as a macro, meaning that it can contain one or more instructions as well as conditional statements and repeated blocks. The macro starts running immediately and, if it takes long enough to complete, its progress can be monitored on the Program screen. While the macro is running, more macros can be sent to the CTC100. Up to 10 macros can run at the same time, although only the first four are shown on the Program screen. Any macro sent to one of the I/O ports must be written on a single line, otherwise it will be interpreted as several macros to be run concurrently. Each macro can have up to 4096 characters, while individual instructions or arguments can have up to 1024 characters each. Instructions and arguments are case insensitive and can be separated by one or more whitespace characters as well as by special characters such as parentheses, brackets, equals signs, etc. Macros can also be stored as text files on a USB memory device. When the USB device is plugged into the CTC100, the macro can be run from the Program window or called from other macros, just like a saved macro. It’s easier to edit long macros when they are saved as text files, since they can then include multiple lines and comments. Macros can be saved under a name, and a macro can call other, saved macros by name (macros must not, however, call themselves recursively). If a macro is saved under a name that is the same as an instruction, the saved macro takes precedence if the command is issued with a capital first letter; the instruction takes precedence if the command has a lower-case first letter. Most macro instructions correspond to buttons on the Setup screens, and the instruction names are the same as the button names. For example, the instruction to change the RS-232 baud rate is

```text
System.COM.RS-232; the corresponding button is found in the “System” tab of the Setup screen,
```

in the “COM” column, and is named “RS-232”.

## Connecting to the CTC100

### RS-232

The CTC100’s RS-232 port is a 9-pin female D-sub connector. The connector is not present if the GPIB option is installed. The CTC100 is a DCE device and should be connected to a PC with a straight-through, DB9 male to DB9 female RS-232 cable (sometimes called a “modem cable”, as opposed to a “null modem cable”). Depending on the capacitance of the cable, the maximum cable length is about 50 feet at 9600 baud and 4 feet at 115200 baud. The pin assignments are:


<!-- PDF page 92 | manual page 80 -->

```text
Pin Description
```

```text
1 Not connected
```

```text
2  CTC100 data out
```

```text
3  CTC100 data in
```

```text
4 Not connected
```

```text
5  Signal ground
```

```text
6 Not connected
```

```text
7 RTS (Request to Send; CTC flow control in)
```

```text
8  CTS (Clear to Send; CTC flow control out)
```

```text
9 Not connected
```

The RS-232 outputs (pins 2 and 8) are not active unless a voltage greater than +2.7 V or less than –2.7 V is present at the receive pin (pin 3). The outputs are ±5V instead of the more standard ±10V, and may therefore not work with some older computers. However, the CTC100 can still receive ±10V signals. The RS-232 interface does not echo characters back as they are received. The RS-232 interface can use RTS/CTS hardware flow control; if enabled, the CTC100 pulls pin 8 high to indicate that the PC can send data, and low to indicate that the PC should not send data. Similarly, the CTC100 stops sending data whenever the PC pulls pin 7 low. The RS-232 interface has no parity, 8 bits, and 1 stop bit. The baud rate can be selected from the System Setup menu.

### USB device port

The CTC100 has a USB 1.1 device interface that can be connected to a PC with a standard USB A-to-B cable. The CTC100 appears on the PC as a virtual COM port, and any software that can communicate with an RS-232 port can be used to send remote commands to the CTC100. The USB driver for Windows and Mac OS X can be downloaded from the FTDI website:

```text
https://www.ftdichip.com/Drivers/VCP.htm
```

The port’s baud rate and hardware flow control settings on the PC must match the settings on the CTC100. By default the baud rate is 9600 and flow control is off. If the CTC100 is turned off and back on again while the PC application is running, the PC application must be closed and re-opened before it can communicate with the CTC100. This is a limitation of Windows that applies to all Communications Device Class (CDC) USB devices.

### USB host port

Macros can be imported from a USB hard drive or flash key. Save the macro as a text file (its

```text
name must end with “.txt”) and copy it to a folder named “macros” in the topmost directory of the
```

USB device. When the device is plugged into the CTC100, up to six buttons with the names of the text files appear in the System.Macro menu. A macro can then be run by touching the button with its file name. If the USB device is unplugged, the corresponding macro buttons disappear but any running macros continue to run. One macro can be saved in the topmost directory of the USB device under the name “autorun.txt”. This macro automatically runs each time the USB device is plugged into the CTC100. The USB storage device should have a FAT16 or, preferably, a FAT32 format. It should not contain any files other than the files for the CTC100.


<!-- PDF page 93 | manual page 81 -->

### GPIB

CTC100 units can be ordered with or without a GPIB port. If GPIB is requested, it replaces the RS-232 port. Although any standard GPIB cable can be used, due to space restrictions a single- ended cable (such as a National Instruments X5 cable) is recommended. No more than three GPIB cables should be stacked on a single GPIB connector, and no more than 14 devices can be connected to a single GPIB interface. The total length of all GPIB cables must not exceed 2 meters per instrument or 20 meters, whichever is less.

### Ethernet

Remote commands can be sent to the CTC100’s Ethernet interface using the following methods. The CTC100 automatically determines which method is being used.

• Sending ASCII text in a raw TCP/IP stream to port 23
• Sending ASCII text in UDP packets addressed to port 23
• A telnet connection to port 23
The IP address must be set before the Ethernet interface can be used. The CTC100 only accepts commands from one client. After a command addressed to port 23 is received, the CTC100 ignores commands from all other clients until the System.IP.Close button is pressed, the client closes the connection, the connection times out due to inactivity, or the instrument is rebooted. It’s not necessary to connect to your building’s network to use an Ethernet connection; the CTC100 can be connected directly to your computer with a standard Cat 5 cable. Use the following procedure to test an Ethernet connection: 1. Connect the CTC100 to your computer with a standard Cat5 Ethernet cable. 2. Enter a suitable IP address into the CTC100's System menu. If the CTC100 is directly connected to the computer (nothing else is connected to the network), assign 192.168.0.1 to the computer with a subnet mask of 255.255.0.0, and 192.168.0.2 to the CTC100. 3. Open a command line on your computer and try pinging the CTC100, e.g. type ping 192.168.0.2 (or whatever the CTC100’s IP address is). 4. Install a Telnet client, such as Tera Term, on your computer. Open a new connection with Host set to the CTC100’s IP address and Service set to Telnet. If using Tera Term, select Setup > Terminal and change the Receive New-line to CR+LF. 5. If a connection was successfully made, the CTC100’s System.IP.Close button should no longer be greyed out. If you touch the System.IP.Status button, you should see information about the connection. 6. Type popup hello and press Enter. A popup window should appear on the CTC100's screen. 7. Type description and press Enter. The CTC100 should return an instrument description string.

### Troubleshooting communications problems

If the remote interface does not respond at all, try the following:

• If using RS-232, make sure the baud rate is set correctly.
• Make sure that each line of text sent to the CTC100 ends with a linefeed character (decimal
```text
10 = hex 0x0a = ‘\n’).
```

• Try viewing the System.COM.History window. This will tell you if the CTC100 is
receiving anything at all.


<!-- PDF page 94 | manual page 82 -->

• Try sending the command “popup hello”. This command produces a response that is easy to
see (a popup window appears) and only requires that the interface work in one direction. Next, send the command “description”, which should generate a response.

### Communication, assembly, and run-time errors

If the CTC100 is unable to receive a macro due to a problem with the I/O port, a communication error may be generated and the macro does not run. If the macro is successfully received, the CTC analyzes it and any macros that it calls to ensure that:

• Each instruction is valid, and
• The arguments for each instruction are valid; for example, if the instruction takes an integer
value, the argument must be an integer; if the instruction has a list of acceptable values, the argument must be one of those values. Numeric values are not tested at this time to see if they fall within acceptable limits, since those limits may change as the macro runs. If the macro fails one of these tests, it doesn’t run and an assembly error is reported. If the

```text
System.COM.Verbose setting is Medium or High, the CTC100 reports the error by sending an
```

I/O port message that begins with the word “Error”. If the Verbose setting is “Low”, a message is placed on the error queue and can be retrieved with the “geterror” instruction. At this point, the macro is displayed on the Program screen and starts to run. As each instruction is executed, errors can occur if:

• The instruction tries to change a value that can’t be changed; for example, it tries to set the
value of an input channel.

• The instruction existed at assembly time but not at run time; for example, the name of a
channel was changed after assembly, and the instruction uses the old channel name.

• The instruction tries to set a parameter to a value outside the allowed limits.
If a run-time error occurs, the instruction in question is not executed, but the macro continues to run. If Verbose is set to Medium or High, an error message is sent to the I/O port; if Verbose is set to Low, a message is placed on the error queue.

### Concurrent macros

Because macros can run for a long period of time or even indefinitely, when the CTC100 receives a macro over an I/O port, it may start running before the previous macro has finished. In addition, it’s possible to run multiple instances of a saved macro simultaneously. The CTC can run up to 10 concurrent macros received over any one I/O port and up to 50 concurrent macros from all sources combined (including the startup macro, macros received over all of the I/O ports, and macros started from the Program screen). If more than this number of macros is received, a “Too many macros” assembly error is generated and the macro does not run. If the CTC is turned off and turned back on again, macros that were running when the CTC100 was turned off are not restarted. Macros start running in the order that they were received. If each message sent to an I/O port contains only one instruction, the instructions always run sequentially in the order that they were sent.


<!-- PDF page 95 | manual page 83 -->

### Macro names

Each running macro has a name that can be used by the kill instruction to stop the macro and also appears in a tab on the Program screen. It is possible to have two or more macros with the same name running. If a macro is started by a remote command with 32 or fewer characters, the macro name is the same as the remote command. If the command has more than 32 characters, the CTC100 assigns the name “Program XY”, where XY is a two-digit number. If a macro is started from the Program screen, its name is the text in the Input field. If the Input field contains more than 32 characters, the macro name is “Program XY”, where XY is a two-digit number. If the macro was started by pressing a macro button on the System screen, the macro name is the text on the macro button. If the name is too long for the button and has been truncated on screen, the full name of the macro is used. A macro can change its own name with the name instruction. Use “kill.list” to get the names of all currently-running macros.

## Command syntax

instruction = argument instruction += argument instruction? Many instructions must be followed by some sort of value. The value must be separated from the instruction by whitespace and/or an optional equals sign. Numeric values can be incremented using the + operator. There is no – operator, but the + operator can be used with negative arguments. If the argument is selected from a list, it can also be incremented using the + operator. An integer argument must be supplied that indicates how many places to advance in the list. If the value is incremented past the end (or beginning) of the list, it wraps back to the beginning (or end) of the list. If a question mark follows the instruction, no argument should be provided, and the CTC100 replies with the current value of the setting. The reply also appears on the Program screen if the appropriate tab is selected. For example, "Out 1.value" = 5 sets the value of channel “Out 1” to 5 watts. The equals sign is optional and everything is case- insensitive. Since the channel name “Out 1” has a space, the instruction has to be in quotes or it will be interpreted as two separate instructions. The argument must be outside the quotes. To reduce the need for quotes, spaces can be omitted from instructions. For example: "Out 1.IO type" = "meas out" is equivalent to:

```text
Out1.IOtype = "meas out"
```

Spaces cannot be omitted from arguments. The command: "Out 1.value" += 1


<!-- PDF page 96 | manual page 84 -->

increases the value of channel “Out 1” by 1 watt. The equals sign and the spaces before and after the + are optional. This command: "Out 1.value" += -1 decreases the value of channel “Out 1” by 1 watt, while the query: "Out 1.value?" is a request for the value of channel “Out 1”.

```text
In1.lopass += 1
```

Since the lowpass filter setting must be chosen from a list of possible values (“1 s”, “3 s”, “10 s”, etc.), this instruction sets the filter to the next setting on the list, rather than incrementing the lowpass time constant by one second. For example, if the filter setting was “3 s”, it would be “10 s” after the above remote command was issued. (instruction) (argument) "instruction" "argument" Instructions and arguments are normally separated by spaces. If an instruction contains spaces, the spaces can just be omitted, but if an argument contains spaces, the argument must be enclosed in parentheses or quotation marks. Parentheses can be nested, but quotation marks cannot. Two quotation marks in a row before an instruction results in an “empty instruction” assembly error. These two instructions are equivalent:

```text
popup "Hello world!"
```

popup(Hello world!) If an argument doesn’t contain any spaces, it doesn’t have to be enclosed in quotes or parentheses.

```text
popup Hello!
```

Whitespace can be included before or after parentheses or quotes but is not necessary.

```text
[instructions]1
```

A group of instructions can be repeated by enclosing it in square brackets and placing the number of repetitions after the right bracket.

```text
[print Hello  pause 1 s  print world!  pause 1 s]3
```

Whitespace is not necessary before or after square brackets. If the left bracket is omitted, all instructions from the beginning of the macro to the right bracket are repeated. If the right bracket is omitted, all instructions after the left bracket do not run. A negative number after the right bracket causes the group of instructions to repeat indefinitely. Therefore,

```text
[print Hello pause 1 s]-1
```

is equivalent to

```text
while (1) { print Hello pause 1 s }
```


<!-- PDF page 97 | manual page 85 -->

list

```text
menu.list
```

```text
instruction.list
```

### List

prints a list of top-level menus. If the .list suffix is appended to the name of any menu (System, Channel, System.COM, Channel.PID, etc.), the CTC100 lists the available instructions for the menu or submenu. If appended to an instruction, the .list suffix returns a list of arguments required for the instruction. A question mark after the .list query is optional. The .list suffix is only available for instructions that set some sort of variable and is not available for program flow instructions such as if, while, abort, and kill. In the examples that follow, the first line is the remote command, while the remaining lines are the CTC100’s reply.

```text
Out1.list
```

pid., Name, Value, Off, Low lmt, Hi lmt, Units, IO type, Plot, Logging, Stats, Points, Average, SD, Selected, Debug, Cycle, Reset In this case, the reply is a list of arguments that can be appended to the instruction Out1. The dot at the end of pid. indicates that Out1.pid. is another menu, not a complete instruction.

```text
Out1.pid.list
```

Input, P, I, D, Setpoint, Mode, Step Y, Lag, Sq root, Ramp, Memory, T min Since Out1.pid is a menu, the reply lists the instructions available in the menu.

```text
Out1.pid.setpoint.list
```

pid.Setpoint: float

```text
Out1.pid.setpoint is an instruction, so the reply indicates that it takes a single floating-
```

point argument.

```text
Out1.value.list
```

Out 1.Value: float (0.000 - 1200) If an argument has minimum and maximum values, these are shown in the reply. In this case,

```text
Out1.value takes a single floating-point instruction in the range 0 – 1200. Most arguments do
```

not have minimum or maximum values.

```text
pause.list
```

pause: float, { ms, s, min, hr } The pause instruction requires two arguments: 1) a floating-point argument with no bounds, and 2) one of “ms”, “s”, “min”, or “hr”. instruction.help Prints the help text for any instruction that sets a variable. The help suffix is not available for program flow instructions such as if, while, abort, and kill.

```text
if (condition) { instructions }
```

```text
while (condition) { instructions }
```

else { instructions } Conditional statements consist of an if or while statement followed by a condition, one or more instructions in curly brackets, and possibly an else clause. The condition must be in parentheses if it contains spaces or if it compares two or more values.


<!-- PDF page 98 | manual page 86 -->

The condition can contain numeric values, queries that do not require any arguments, and comparison operators (“!=”, “=” “<”, “<=”, “>”, and “>=”). The condition can also include ‘||’ (or) operators and ‘&&’ (and) operators. For example, the following causes a macro to wait until temperature In1 is between 39 and 41 degrees:

```text
while (In1 < 39 || In1 > 40) { pause 1 s }
```

The pause instruction is not necessary, but it helps to reduce the load on the CPU. Conditional statements must be followed by curly brackets, otherwise the statement has no effect. There is no “else if” statement. Parentheses cannot be used within a conditional statement to affect the order in which parts of the statement are evaluated. When the name of a channel is used within a conditional term, it is sometimes unclear whether it should be treated as a query of the channel’s value or as a character string. In these cases, the channel name (or any other conditional term) can be preceded by a dollar ($) sign to ensure that it is treated as a string, or by a pound (#) sign to ensure that it is treated as a query. For example:

```text
if (Out1.PID.Input==$In1) { Out1.PID.Input = In2 }
```

In this example, the dollar sign ensures that the PID input channel is compared with the string “In1”, not the numeric value of channel In1. Dollar signs can only be used in this way within if or while conditions. Conversely, a channel name (or any other conditional term) can be preceded with a hash (#) to force the CTC100 to treat it as a query. Since conditional terms are treated as queries by default, the pound sign is only required if you’ve changed a channel name to a numeric value that don’t contain any letters. For example, if you’ve renamed one of the I/O channels “2”, this statement:

```text
while (#2<50) { pause 1 s }
```

pauses the macro until the value of channel “2”, not the number 2, is greater than or equal to 50. #variable 0.0 The hash character defines a variable and assigns it a floating-point value. The value can then be queried with #variable? and can also be used as an argument for any instruction that takes a numeric argument. The #variable instruction consists of a hash (#) immediately followed by a variable name. The variable name can be any string up to 32 characters long, but spaces are not allowed within the variable name or between the pound sign and the variable name. Variable names are not case- sensitive. For example: #x=10.2 #x? defines a variable “x” and sets its value to 10.2, then queries the value of x. The equals sign is optional. Variables can be used by the macro in which they are defined; by any macros called by that macro; and by the macro that called it. A macro cannot access variables defined by other, concurrently-running macros. In addition, once a macro finishes, all variables defined by the macro are deleted. The value of an undefined variable is zero. When macros are sent over a serial port (as opposed to being loaded from a text file on a USB storage device), the macro can have at most one line, and therefore all variables must be defined and used on a single line. Therefore, if the command #x=10.2 is sent over the serial port, and at a later time the command


<!-- PDF page 99 | manual page 87 -->

#x? is sent over the serial port, the response is “0” because the CTC runs each line of text as a separate macro, and the variable “x” has not been defined in the second macro. The four basic arithmetic operations (+, -, /, *), power (‘^’), bitwise ‘and’ (‘&’), and bitwise ‘or’ (‘|’) can be applied to variables: #x=2 #x+=8 #x-=1 #x*=2.6 #x/=7 #x^=2 #x&=2 #x|=2 Spaces are not allowed before the *, /, -, and ^ operators. The equals sign is optional and can be replaced with a space. The CTC100 has three virtual channels that behave like much like variables. However, while a variable can only be used by the macro that defined it, the value of a virtual channel can be accessed by any macro. The value of a virtual channel also persists after the macro ends. Also, the value of a virtual channel is only updated when an ADC conversion occurs, but the value of a variable is updated without any lag when an instruction changes its value. Finally, virtual channels can be plotted on-screen and logged to USB, while variables cannot (except by assigning their value to a virtual channel). Once defined, a variable can be substituted for any numeric argument. For example, the macro: #y=5 Out1=#y sets the value of channel “Out 1” to 5. When #variable is used as an argument, a question mark can optionally be added after the variable name to indicate that the variable is being queried: #y=5 Out1=#y? Variables can be used within conditional statements. The macro: #x=0 while (#x<3) { #x+=1 Out1=#x pause 1 s } cycles through the “while” loop three times, setting channel “Out 1” to 1, then a second later to 2, and another second later to 3. The CTC100’s macro system does not support equations. For example, a statement of the form “#x = #y + #z” is not allowed. More generally, each CTC100 argument can only contain a single term. #instruction A single-instruction query with no arguments, if preceded by a pound sign, can be substituted for any numeric argument. The instruction cannot contain quotes, parentheses, or spaces. For example:

```text
Out1.PID.setpoint = #Out2.PID.setpoint
```

sets Out 1’s feedback setpoint equal to Out 2’s setpoint. The CTC100 automatically appends a question mark to the argument (resulting in the query “Out2.PID.setpoint?”), and evaluates the resulting instruction at run time. #list? Prints a comma-separated list of variables that have been defined within the macro.


<!-- PDF page 100 | manual page 88 -->

"Macro name" Macros can be defined with the define instruction; by saving a macro from the Program screen; or by plugging in a USB drive containing macros in the form of text files. Once a macro has been defined, it can be called by including its name in another macro (the “parent macro”). When the parent macro is assembled, the macros it calls are expanded to their component instructions. Up to six levels of macro calls are allowed. Variables declared in the parent macro are also valid in, and can be modified by, the child macro. For example, define a macro called “multiplyXY” by sending the following text to the CTC100:

```text
define multiplyXY (#x*=#y)
```

Subsequently, “multiplyXY” can be called to modify the variables of a parent macro: #x=3 #y=4 multiplyXY #x? 12.0000 A subroutine macro must consist of one or more complete instructions with arguments. Macro calls cannot be used to substitute text into arguments. Like normal instructions, macro names are not case-sensitive. However, if a macro has the same

```text
name as a built-in instruction, the macro takes precedence if it is called with a capitalized first
```

letter, while the instruction takes precedence if it is called with a lower-case first letter. Errors: If the child macro contains any invalid instructions, an assembly-time error occurs and neither macro runs. A macro cannot be both defined and called by another macro; either an assembly-time “not a valid instruction” error will occur, or an older version of the macro will be called instead of the new one.


<!-- PDF page 101 | manual page 89 -->

# Remote instructions

In the following listing, words in Courier font represent text that may be sent to or received from the CTC100 over RS-232, USB, GPIB, or Telnet, or via a text file on a USB memory device. Words in italicized Courier are placeholders that should be replaced with other names or values; for example, when the word Channel appears it should be replaced with the name of a data channel like In1. If an argument is enclosed in quotation marks and contains spaces, it must be enclosed in quotes or parentheses. If the argument doesn’t contain any spaces, the quotes can be omitted.

## Miscellaneous instructions

abort Stops the macro. This instruction only affects its parent macro. Use the kill instruction to stop other, concurrently-running macros.

```text
customCal <channel>, <calibration table>
```

Loads a custom calibration table. The calibration table must be formatted as described in the “Custom calibration table” section (page 32), except the table must be on a single line, it must be enclosed in quotes, and the maximum table length is 1024 characters. If the channel name contains a space, the space must be included. For example:

```text
customCal "In 1", "units = °C 0, 100.00, 10, 103.90, 20, 107.79, 30, 111.67"
```

If the channel name is recognized, the command returns the content of the Cal > Detail screen with newlines removed. description Writes a string similar to the following to the I/O port: CTC100 Cryogenic Temperature Controller, version: 0.135, S/N 92001 It’s not necessary to use a question mark with this instruction.

```text
getLog[.xy][.reset][.v] "channel", time
```

Gets a data point from the log. The first argument is the name of a channel. The second argument is one of the following:

• The desired time of the data point, in milliseconds since 1970. If the time is not available in
the log, the point at the closest available time is returned.

• first to get the oldest point in the log.
• last to get the most recent point in the log.
• next to get the point after the one that getLog last fetched from the channel. If the next
point has not been acquired yet, the CTC100 waits for it to be acquired. If getLog has not been used on this channel since the CTC100 was turned on or since getLog.reset was last issued, the last point in the log is returned. If the .xy option is added to the instruction, both the time (in milliseconds since 1970) and the value of the point are reported; otherwise, only the value is reported.


<!-- PDF page 102 | manual page 90 -->

The .reset option resets the “next” argument for all channels; the next time the instruction “getLog channel, next” is issued for any channel, the last point in that channel’s log will be reported. No arguments should be used with the “reset” option. The .v (verbose) option adds the name of the channel to the reply. The name of the channel is also added if the System.Com.Verbose setting is “High”. For example, the macro

```text
getLog.reset   while (1) { getLog "In 1", next }
```

transmits the value of channel In 1 each time a new value is logged. “getLog? channel” returns the number of data points that can be read with “getLog channel, next” before the end of the log is reached. For example, to read all logged data for channel 3A, first issue the following instructions:

```text
getLog "In 1", first   getLog? "In 1"
```

Then, send the instruction “getLog "In 1", next” the indicated number of times. Errors: if the channel does not exist, a run-time error occurs.

```text
getOutput
```

Returns a single comma-separated string containing the current value of all channels. The values are always reported in the same order, which can be determined with the getOutput.names instruction. Note that getOutput returns the most recent ADC reading, while getLog.last returns the most recent logged data point, which is usually the average of 1–100 ADC readings, depending on the logging interval.

```text
getOutput.names
```

Returns a single comma-separated string containing the names of all channels.

```text
getOutput.units
```

Returns a single comma-separated string containing the units of all channels. group 1 Changes the channel selection group. The group must be a number between 1 and 4, inclusive. lasttouch Indicates how many seconds have elapsed since the user last touched the touchscreen or pushed a button. If the user has not touched the touchscreen or a button since the CTC was turned on, the return value indicates how many seconds have elapsed since the CTC100 finished booting. menu { Select Channels, Show Data, Program, Setup, Help, Output Enable } menu 1 Makes the CTC100 behave as if one of the front-panel buttons has been pressed. The argument can be the name of a front-panel button or a numeric value between 1 and 6, inclusive ( 1 for “Select Channels”, 2 for “Show Data”, etc). “Menu += 1” advances the CTC100 to the next menu; issuing the “Menu += 1” instruction while the Setup menu is showing brings up the Select Channels menu, not Help.

```text
outputEnable { on, off }
```

Enables (outputEnable = on) or disables (outputEnable = off) all heater outputs and ±10V analog outputs. Issuing this instruction is the same as pressing the Output Enable button, but no pop-up window appears and the user doesn’t have to confirm that the outputs should be enabled.


<!-- PDF page 103 | manual page 91 -->

selectNone Deselects all channels in all selection groups.

```text
systemtime "month day year hours:minutes"
```

```text
systemtime.dmy day/month/year
```

```text
systemtime.hms hours:minutes:seconds
```

```text
systemtime.mdy month/day/year
```

```text
systemtime.ms 0
```

```text
systemtime.smh seconds minutes hours day month year
```

The systemtime instruction is similar to System.Other.Time and System.Other.Date, except that it 1) allows both time and date to be set or queried with a single instruction; 2) provides the time to the second instead of the minute; and 3) supports several different formats:

• "Systemtime" sets or reports the time and date in the same format as
```text
System.Other.Time and System.Other.Date, i.e. "Apr 7 2011 11:48 am".
```

• "Systemtime.dmy" sets the date in the format day/month/year or day-month-year.
• "Systemtime.hms" sets the time in the format hours:minutes:seconds, where hours is a
value between 1 and 23.

• "Systemtime.mdy" sets the date in the format month/day/year or month-day-year.
• "Systemtime.ms" sets the time as the number of milliseconds since midnight on January
1, 1970 UTC.

• "Systemtime.smh" sets the time as six integers indicating the seconds, minutes, and
hours since midnight, the day of the month, the number of the month, and the year.

## IEEE 488.2 Instructions

The following instructions are intended for use with the GPIB interface, but can be issued through any of the CTC100’s I/O ports. These instructions ignore the Verbose setting: a query instruction always returns the value only, while a set instruction always returns nothing. They also do not take the “.list” or “.help” suffixes. Integer arguments can be supplied as hexadecimal values with the prefix “0x” (the number zero followed by a lower-case letter x); for example:

```text
*ASE 0x10
```

sets the Alarm Status Register to hex 10 (decimal 16). Queries always return values in decimal format.

```text
*ASE 0
```

```text
*ASE?
```

Sets (or gets) the value of the Alarm Status Enable (ASE) register. If a bit of the ASR is set and the same bit of the ASE is also set, bit 0 of the Status Byte register is set.

```text
*ASR?
```

Returns the current value of the Alarm Status Register (ASR), and then clears the register. The Alarm Status Register is a 32-bit integer that indicates which alarms were triggered since the last time the *ASR? command was issued. Each of the CTC100’s input channels is assigned a bit in the Alarm Status Register. When an alarm is tripped, the channel’s bit in the Alarm Status Register is set. The bit is not cleared when the alarm turns off. Use the channel.alarm.mask instruction to determine which bit a particular channel is associated with.

```text
*CLS
```

Clear Status. Sets all status registers to zero, disabling all standard events.


<!-- PDF page 104 | manual page 92 -->

```text
*DMC "Macro name" "Macro content"
```

Define Macro Command. Identical to the define instruction. Defines a macro, saving the text in the CTC100’s local memory. Note that the macro content, like all instruction arguments, must be 1024 or fewer characters in length.

```text
*EMC { 0, 1 }
```

```text
*EMC?
```

Enable Macro Commands. Sending the command “EMC 0” disables macro expansion but does not affect macros that are already running. *EMC? queries whether macros are enabled and returns either 0 (macros disabled) or 1 (macros enabled). Since the state of *EMC does not persist when the CTC100 is rebooted, macros are always enabled when the CTC100 is turned on.

```text
*ESE 0
```

```text
*ESE?
```

Sets (or gets) the value of the Standard Event Status Enable (ESE) register. If a bit in the ESR register is set and the corresponding bit in the ESE register is also set, bit 5 of the Status Byte register is set.

```text
*ESR?
```

Returns the value of the Event Status Register (ESR), and then clears the register. The eight bits of the Event Status Register are assigned as follows:

```text
Bit  Value Description
```

```text
7 128 Power On: set when the instrument is turned on.
```

```text
6 64 User Request: set when the user touches the front panel or presses a menu key.
```

```text
5 32 Command Error: set when an assembly error occurs in a GPIB macro.
```

```text
4 16 Execution Error: set when a runtime error occurs in a GPIB macro.
```

```text
3 8 Device Dependent Error: always 0.
```

```text
2 4 Query Error: always 0.
```

```text
1 2 Request Control: not used. always 0.
```

```text
0 1 Operation Complete: set by the *OPC command.
```

```text
*GMC? "Macro name"
```

Get Macro Command. Prints out (to the I/O port that received the command) the text of a macro.

```text
*IDN?
```

Returns an identification string with the following format:

```text
Manufacturer, Model number, serial number, version
```

where serial number is the instrument’s five-digit serial number and version is the firmware version number.

```text
*LMC?
```

Learn Macro Command. Returns a comma-separated list containing the names of all available macros.

```text
*NOP
```

No Operation. Does nothing.

```text
*OPC
```

Operation Complete. Pauses the parent macro until all ongoing CTC100 operations have finished, then sets the Operation Complete bit in the Event Status register. *OPC is intended to indicate that all previous instructions in the macro have been completed.


<!-- PDF page 105 | manual page 93 -->

```text
*OPC is not generally required because most CTC100 instructions are fully processed before the
```

next instruction in the macro is begun. The exceptions are PID autotuning (i.e., channel.tune.mode) and ramp-to-setpoint (channel.setpoint, if channel.ramp is nonzero). It’s also possible to overlap instructions by sending a macro before the previous macro has finished.

```text
*OPC waits for all autotuning processes to finish, regardless of whether they were started by the
```

parent macro or not. It also waits for all setpoint ramps to finish, regardless of how those ramps were started. Finally, if two or more macros are running at the same time, *OPC waits until all other macros started by the source port have finished running before setting the Operation Complete bit. If the GPIB port starts two macros that contain *WAI?, *OPC?, or *OPC instructions, the result is a deadlock and both macros pause indefinitely. A deadlock does not occur if the two macros were received on different I/O ports or if one was started from the front panel. While *OPC is waiting, new commands received over the source port are held in the input buffer. The commands are not processed until *OPC has finished waiting.

```text
*OPC?
```

Identical to *OPC, except that instead of setting the Operation Complete bit, *OPC? writes “1” to the I/O port once all tuning processes, setpoint ramps, and GPIB macros have finished.

```text
*PHO
```

Port holdoff. Prevents the I/O port that received this instruction from processing any incoming messages until the current macro (the macro that contains the *PHO instruction) has finished running. Once the current macro is finished, the I/O port returns to its normal state and *PHO has no further effect. Not a standard IEEE488.2 instruction.

```text
*PMC
```

Purge Macro Commands. Erases all locally-stored macros. Does not affect macros stored on USB memory devices.

```text
*RST
```

```text
*RST is equivalent to turning the instrument off and back on again, except the Power On bit of
```

the Event Status Register is not set. *RST has the following effects:

• Outputs are disabled (as if the “Output enable” button were pressed).
• All currently-running macros are stopped, regardless of whether the macros were started
by the GPIB interface, another I/O port, or the Program screen.

• The instrument returns to the Select screen.
• Partially-received instructions on all I/O ports are cleared.
• All pending transmissions on all I/O ports are cancelled.
• The error queues for all I/O ports are cleared.
• The plot screen returns to showing the most recent data on autoscaled Y axes.
• The instrument automatically triggers at the rate set with the “A/D rate” control.
• All log data is stored in the CTC100’s RAM is erased. Logs on USB devices are not
affected. Unless data is being logged to a USB storage device, all graphs on the Plot screen are empty after a *RST command.

```text
*SRE 0
```

```text
*SRE?
```

Sets (or gets) the value of the Service Request Enable (SRE) register. If a bit of the Status Byte register is set and the same bit of SRE is also set, a GPIB Service Request is generated.


<!-- PDF page 106 | manual page 94 -->

```text
*STB?
```

Returns the value of the Status Byte (STB) register. The 8 bits of the Status Byte are assigned as follows:

```text
Bit  Value Description
```

```text
7 128 Unassigned. Always 0.
```

```text
6 64 Requested Service: set when the CTC100 issues a GPIB service request.
```

```text
5 32 Event Summary Bit: set when a bit is set in both the ESE and ESR registers.
```

```text
4 16 Message Available: set when data is waiting to be read on the GPIB port.
```

```text
3 8 Unassigned. Always 0.
```

```text
2 4 Error Available: set when errors are waiting in the error queue. This bit will
```

never be set unless System.COM.Verbose is set to Low.

```text
1 2 Unassigned. Always 0.
```

```text
0 1 Alarm: set when an alarm is triggered, if the bit that’s set in the alarm’s mask
```

(see the channel.alarm.mask instruction) is also set in the ASE register.

```text
*TRG
```

Trigger command. Identical to the Group Execute Trigger (GET) bus message. Causes all channels to read their outputs. The amount of time that it takes to process this command is twice the value of the “A/D rate” setting. After receiving a trigger command, the CTC100 stops automatically acquiring data. The inputs are only read, and PID feedback loops only update their outputs, when a *TRG command or a GET message is received. PID feedback outputs will not function properly unless the CTC receives *TRG commands or GET bus messages at the rate specified with the System.Other.A/D rate instruction. To resume automatic sampling, set the A/D rate using System.other.A/D rate. For example, "System.other.A/D rate" = 100 sets the CTC100 to automatically sample every 100 milliseconds.

```text
*TST?
```

Self-test. Returns a numeric error code that indicates whether data has been dropped and whether ADC conversions are occurring at the correct rate.

• First two digits: number of times ADC data has been dropped because of timing issues, or
30, whichever is smaller.

• Third digit: the lowest-numbered slot from which data was dropped; zero if no data has
been dropped.

• Fourth and fifth digits: ADC conversion rate; 00 = 100% of the expected value (as set by
```text
System.Other.A/D rate); 01=101% of expected, 99=99%, etc. A value of 99 or
```

101% is usually not a problem and indicates that the line frequency is not exactly 50 or 60 Hz, or that the CTC100’s clock is running slightly slow or fast. A value significantly different from 100% may indicate a problem with the circuit that synchronizes the ADC conversions to the AC line frequency. The first 3 digits are cleared each time

```text
*TST? is issued.
```

For example, 13400 would indicate 13 read misses on slot 4 since the last time *TST? was issued, and that the system clock is operating normally.

```text
*WAI
```

Wait to Continue. Pauses the parent macro until other macros received on the same port, all PID tuning processes (regardless of how they were started), and all setpoint ramps have finished.


<!-- PDF page 107 | manual page 95 -->

Identical to *OPC, but doesn’t provide any explicit indication to the I/O port when the wait is complete.

## Program menu

The program. prefix can be used but is not necessary for these instructions. abortMacro "Macro content" Defines an abort macro. The abort macro is run if the macro that defined it is aborted with an abort or kill instruction, or is stopped from Program or Setup screens. The abort macro is not

```text
run if the macro ends normally, if a *RST instruction is issued, if a reset(running macros)
```

instruction is issued, or if a reset(all) instruction is issued. The abort macro also does not run if the macro is aborted before the abortMacro instruction is reached; therefore, this instruction should usually be at the beginning of the macro. The abortMacro instruction only affects the macro that called it, and has no effect on any other macros. clearerrors Erases all error messages for the port over which the instruction was transmitted. Also clears all messages from the System.Com.Errors window, regardless of which port generated them. cls Clears the “messages” window on the program screen, if the program is selected on the program screen’s tab bar. There is no cls? query

```text
define "Macro name", "Macro content"
```

Saves a macro. The first argument is a file name under which to save the macro; the second argument is the content of the macro. Once a macro is saved, it can be called from another macro by issuing the file name like any standard instruction. The saved macro can also be started from the Program screen via the Load button or by touching the Progress window. If a macro is already saved under the indicated name, the old macro is overwritten. If a file name conflicts with the name of a built-in instruction, the macro takes precedence if the command is issued with a capitalized first letter; the built-in instruction takes precedence if the command is issued with a lower-case first letter. A single macro cannot both define a macro and call it. Calls to submacros are replaced with the full text of the submacro before the macro starts to run, but the define instruction doesn’t actually

```text
define the macro until run time.
```

Example:

```text
define Hello([print "Hello world!" pause 1 s]3)
```

The macro “Hello” can now be run by issuing the remote command: Hello Like all instruction arguments, the macro content must be 1024 or fewer characters in length. To define a macro longer than 1024 characters, instead of using the define instruction, save the macro on a USB memory device. First, use a text editor on a PC to compose the macro, and save it as a text file. The name of the text file should be the name of the macro plus the extension “.txt”. Copy the text file to a folder named “macros” in the root directory of a USB memory device, and then plug the USB device into the CTC100. The macro should now be available for use as long as the USB device is plugged in.


<!-- PDF page 108 | manual page 96 -->

Errors: If the macro name is longer than 32 characters, it is truncated to 32 characters. If the macro content is longer than 1024 characters, it is truncated to 1024 characters. “define” does not check the contents of the macro for syntax errors. delete "Macro name" delete.all Deletes a saved macro. “Delete.all” deletes all macros saved in the CTC100’s internal memory, but does not delete macros stored on attached USB devices. Deleting a macro has no effect on currently-running macros.

```text
geterror
```

If verbose mode is set to “Low”, error messages generated by remote commands are not transmitted over the remote interface. Instead, they are stored in an error buffer that can hold up to 20 messages. Each I/O port (USB, RS-232, etc) has its own error buffer. The “geterror” instruction returns the oldest message stored in the buffer, and then removes the message from the buffer. If the buffer is empty, “no errors” is returned. Only errors generated by the port over which the geterror instruction was received are reported. If, for example, a geterror is received from the USB port, it only reports errors caused by messages that were received by the USB port. Geterror does not remove messages from the System.Com.Errors window.

```text
kill "Macro name"
```

```text
kill.all
```

Stops all currently-running macros with the given runtime name. The runtime name is assigned with the name instruction and is not necessarily the same as the file name that a macro may be saved under.

```text
kill.all stops all currently-running macros regardless of name or which port started the
```

macro. There is no kill? query.

```text
name "Macro name"
```

Assigns a runtime name to the currently-running macro. A remote command or another macro can then use the kill instruction to stop the named macro. In addition, the name appears on the macro’s tab in the Program screen. The name can be any alphanumeric string up to 32 characters long, and more than one macro can have the same name. The name instruction does not affect the file name that a macro is defined under. Errors: If the runtime name is more than 32 characters long, it is truncated to 32 characters. pause 0.0 { ms, s, min, hr } Pauses the program for the indicated amount of time. For example:

```text
print hello  pause 2 s  print world!
```

prints the word “hello” on the program screen and also transmits “hello” to the serial port that the command was received from. After two seconds, the macro prints and sends “world!”. The pause instruction only affects the  macro that it’s a part of. All other macros continue to run normally. There is no pause? query.

```text
popup "Popup text"
```

popup.close Produces a popup window on the CTC100’s screen with the supplied message. The message can be any alphanumeric string up to 128 characters long. If a help window or another popup message is already showing, it is closed and replaced with the new popup. The user has to press a menu button or the popup window’s “ok” button to dismiss the window.


<!-- PDF page 109 | manual page 97 -->

Popup.close closes any popup or help window currently visible, regardless of how the window was created. If a popup window is visible on-screen, popup? returns the content of the popup window; otherwise, it returns the following text: No popup window is present

portholdoff { on, off } Prevents the IO port that received the parent macro from receiving any more macros until the parent macro has finished running or until a portholdoff = off instruction is encountered.

```text
print "message"
```

Prints the indicated message. The message can be any alphanumeric string up to 128 characters long. If the program’s tab is selected on the program screen, the message appears in the “Messages” area of the program screen. If the program was initiated from the remote interface, the message is also sent through the same remote interface that was used to transmit the program to the CTC. There is no print? query. redraw Redraws the current top-level menu. This instruction closes all pop-up windows that may have been showing, including input windows, the Help window, windows produced with the “popup” instruction, the PID status window, COM port error and history windows, and warning message windows. There is no redraw? query.

```text
run "Macro content"
```

Starts a child macro that runs concurrently with the parent macro. The child macro runs invisibly in the background; any messages that it generates are not printed, and the macro has no effect on the *OPC and *WAI instructions. The parent macro continues to run while the child macro runs.

```text
run should only be used when a child macro needs to run concurrently with the parent macro.
```

Otherwise, macros should be called as subroutines, by including their name in the parent macro without the run instruction.

```text
standby
```

Puts the CTC100 into standby mode, in which the outputs are turned off, data acquisition is paused, macros are paused, the front panel display and system fan are shut off, and the system does not respond to remote commands. The chassis cooling fan may switch on occasionally. Press the "Output Enable" key to exit standby. There is no remote command to exit standby mode.

```text
waitForRamp
```

Pauses the macro until all PID setpoint ramps are complete. To wait for a particular channel’s setpoint ramp to finish, use a while loop; for example:

```text
while (Out1.PID.setpoint != Out1.PID.rampT) { pause 1 s }
```

```text
waitForSample
```

Pauses the macro until an ADC conversion occurs.

```text
waitForTune
```

Pauses the macro until all PID tuning processes are complete. To wait for a particular channel’s tuning process to finish, use a while loop; for example:


<!-- PDF page 110 | manual page 98 -->

```text
while (Out1.Tune.Mode != Off) { pause 1 s }
```

## System setup

system.com.baud { 2400, 4800, 9600, 14400, 19200, 28800, 38400, 57600, 115200, 250000 } Sets the baud rate for the RS-232 and USB-to-PC interfaces. The interface always has no parity,

```text
8 bits, and 1 stop bit.
```

system.com.flow ctl { None, RTS/CTS } Enables or disables hardware flow control for the RS-232 and USB-to-PC interfaces. system.com.verbose { Low, Medium, High } Determines how the CTC100 replies when a remote instruction is processed. Low: the CTC100 only replies when a query is processed. Medium: messages are also produced whenever an error occurs. High: messages are also sent whenever an instruction sets a parameter, and the messages include the names of parameters that are set or queried.

Response to instruction… Verbose level 2A? xyz  2A = 37.47 Low 37.4722 (none)  (none) Medium  37.4722 Error: “xyz” is not a valid instruction (none) High 2A.Value = 37.4722   Error: “xyz” is not a valid instruction   2A.Value = 37.47 system.display.Bright { Min, 2, 3, 4, 5, 6, Max } Sets the brightness of the front-panel display backlight. system.display.Figures { 0, 1, 2, 3, 4, 5, 6 } Sets the maximum number of figures that appear after the decimal point in the replies to remote queries of floating-point channel values, as well as on the front panel display. This setting does not affect how data is stored internally. Each channel also has its own Figures setting that can override this global value. system.display.Monitors { Show, Hide, Off } If set to Show, the CTC100’s internal monitor channels are displayed, logged, and reported by the getOutput command. These channels display printed circuit board (PCB) temperatures for the I/O cards as well as heater current, voltage, and resistance. If set to Hide, the monitor channels are not displayed on-screen but are still logged and still appear in the response to getOutput. If set to Off, the channels are completely disabled: they are not displayed, not logged, and don’t appear in the response to getOutput. system.display.Stats { Off, On } Controls whether statistics are visible in the plot. If set to On and the plot type is single or multiple, the average and standard deviation for each channel for which statistics collection has been enabled (with channel.stats) is shown next to the channel name. Ponytail plots do not show the average and standard deviation, but instead show the offset of each channel, if stats display has been enabled.


<!-- PDF page 111 | manual page 99 -->

"system.display.Monitors" { Show, Hide, Off } If set to Show, the temperature of each I/O card that has a printed circuit board (PCB) temperature sensor is collected, stored, and shown on the Select screen. The system must be restarted before any changes are effective. system.display.Type { Single, Multiple, Custom, Ponytail } Controls the type of plot. On a Single plot, all selected channels appear on a single Y axis. “Multiple” generates a separate plot for each selected channel. “Custom” assigns each selected channel to a plot based on the channel’s Plot setting. “Ponytail” produces a single plot with all selected channels, but each channel’s trace is offset by its initial value. The offset is recalculated whenever the user scrolls or zooms the graph. system.display.Units { °C, K, mK, °F, "" } Sets the system units. Setting the units does not change previously-acquired data; that is, if a value of 22°C is recorded in the log and the units are then changed to °F, graphs and logs will appear to show that a value of 22°F was recorded. If the units are set to an empty string, thermocouple readings are shown in millivolts and RTD and thermistor readings are shown in ohms, even if the sensors have a custom calibration curve with declared units (see the “Custom calibration” section). system.display.XLabels { None, Absolute, Elapsed } Controls the type of label shown at the bottom of the plot. Absolute shows the time and date, while Elapsed shows the relative time in seconds, minutes, hours, or days. system.display.XRange 0 Sets the X range of the plot in milliseconds. Only the plot for the currently-selected group is affected. Errors: a run-time error occurs if the argument is less than 10000 (10 seconds) or greater than

```text
2592000000 (30 days).
```

system.IP.Address 0.0.0.0 Sets the CTC100's IP address. The IP address should be in dotted-decimal notation, i.e. "172.16.0.0". Errors: If part of the specified IP address is not in the correct format (i.e. contains a non- numeric character or a value that is not between 0 and 255), that portion of the IP address is set to zero. The IP address cannot be changed if system.IP.DHCP is set to on. system.IP.DHCP { On, Off } Enables or disables the Dynamic Host Configuration Protocol. If DHCP is enabled and a DHCP server is available on your network, the IP address is automatically set and cannot be changed manually. system.IP.Port 23 Sets the telnet port for Ethernet communications. Remote commands can be sent to the CTC via a telnet connection on the selected port. The port must be a value between 0 and 65535, inclusive, and should normally be set to either 23 (the default) or a value greater than 1024. system.IP.Timeout 1440 Sets the timeout period in minutes for Telnet connections. The CTC100 will close a Telnet connection if it doesn’t receive any messages over the connection for this number of minutes. Any value between 0.1 and 65535 minutes can be used. The default is 1440 minutes (24 hours). system.log.clear { yes, no } Erases log files from the USB device.


<!-- PDF page 112 | manual page 100 -->

• system.log.clear USB erases all logged data from internal memory and is mainly used
to remove old data from the plot screen.

• system.log.clear RAM erases all log files from the current log folder on the USB
device.

• system.log.clear all clears logged data from both USB and RAM.
• system.log.clear? always returns no.
system.log.folder "Folder name" Determines which folder on the USB memory device receives the CTC100’s logged data. If the folder does not exist, it is created. If the folder does exist and it already contains CTC100 logfiles, new data points are appended to the existing files. system.log.interval { off, "0.1 s", "0.3 s", "1 s", "3 s", "10 s", "30 s", "1 min", "3 min", "10 min", "30 min", "1 hr" } Sets the default log interval, which determines how often each channel’s value is written to the log. Individual channels can override this value using the channel.logging instruction. system.log.Log to { RAM, USB, None } Set this parameter to “USB” to begin logging data to a USB memory device, if one is present. Set it to “RAM” to stop logging data to the USB device and store data in local memory, and to “None” to disable logging altogether. If set to “None”, no data appears on the Plot screen. Errors: if “USB” is selected and no USB storage device is present, this parameter automatically switches to “RAM”. system.log.USB { Auto, Manual } If set to Auto, any time a memory device is plugged into one of the CTC100’s USB ports, the CTC automatically begins logging to it. If set to Manual, the user must touch the USB logging dot in the upper-right corner of the screen to begin logging. system.other.A/D rate { 20 ms, 40 ms, 60 ms, 80 ms, 100 ms, 120 ms, 140 ms, 160 ms, 180 ms, 200 ms, 220 ms, 240 ms, 260 ms, 280 ms, 300 ms,

```text
400 ms, 500 ms, 600 ms, 700 ms, 800 ms, 900 ms, 1000 ms } (50 Hz line
```

frequency) system.other.A/D rate { 16.7 ms, 33.3, 50 ms, 66.7 ms, 83.3 ms, 100 ms,

```text
150 ms, 200 ms, 250 ms, 350 ms, 400 ms, 500 ms, 600 ms, 700 ms, 800
```

ms, 900 ms, 1000 ms } (60 Hz line frequency) system.other.A/D rate 0.0 (1 MHz trigger source) Sets the A/D conversion time and determines how often PID feedback loops run. Different arguments are available depending on whether the line frequency is 50 or 60 Hz. If the “Trigger source” jumper on the CTC100’s motherboard is moved to the “1 MHz clock” position, the A/D sampling can set to any value between 10 and 1000 ms. system.other.fan { off, low, medium, high, max, auto } Controls the system fan speed. Settings other than auto can reduce the accuracy of temperature measurements and cause the DC outputs to overheat and shut down. system.other.date "month day year" system.other.time "hours:minutes" Sets the time and date. Note that setting the time and date can adversely affect the display of previously-acquired data. The time string should be in the form “10:57 am”, while the date string should include the month, day, and year in that order, i.e. “Apr 7 2017” or “4/7/17”. system.other.reset { "Running macros", "Saved macros", "Front panel", Ports, "Port settings", Channels, Log, All } Resets some or all user settings. The options have the following effects:


<!-- PDF page 113 | manual page 101 -->

Running macros: stops all running macros. Has no effect on saved macros. Saved macros: deletes all saved macros from the CTC100’s internal memory, but does not delete macros from USB memory devices. Has no effect on running macros. Display: Resets all System.Display settings to their factory defaults. Returns the front panel to the Select menu, de-selects all channels in all groups, and erases locally-stored log data (data on USB drives is not affected). Returns all plots to autoscaled X and Y with a 1 minute X range and changes the plot location of all channels to 1. If a *TRG remote command was previously received, re-enables automatic A/D conversions. Hides the monitor channels. Ports: Closes all I/O ports and re-opens them. USB and Telnet connections will be lost. The port settings (baud rate, IP address, etc.) remain unchanged. Port settings: Resets all I/O port settings to their factory defaults. Channels: Resets the settings on the Channel menu for all channels to their factory defaults. Also sets the A/D rate to 100 ms. Log: Resets the default log rate to 1 second, sets the log rate for each channel to the default (global) value, and enables automatic logging to USB. If a USB storage device is attached, erases log files in the root directory and begins logging to USB. All: resets all of the above items. system.other.Volume { off, 1, 2, 3, 4, 5, 6, 7, max } Controls the volume of all tones and alarm sounds played through the CTC100’s speaker.

## Channel setup

Channel 0.0 To set the value of an output channel, send the name of the channel followed by the new value. Attempting to set the value of an input channel, or attempting to set the value of an output channel when outputs are disabled, produces a run-time error. Setting the value of an output channel that’s under feedback control has no effect, but no error is generated. <channel>.value? always returns the current value of the channel, regardless of whether the channel is an input or an output or whether outputs are enabled or disabled. Examples: Out1 = 1.0 Sets channel Out 1 to output 1 watt of power. Note that spaces in the channel name should be omitted. 2A? Queries the output of channel 2A. If System.Com.Verbose is set to Low or Medium , the response is just a single value, such as: 37.4722 If System.Com.Verbose is set to High, the response is: 2A = 37.4722 If sensor 2A is not connected or is out of the range of its calibration data, the reported value is “NaN” (not a number).


<!-- PDF page 114 | manual page 102 -->

For input channels and measured output channels, the current value reported by the CTC100 is the most recent ADC reading (after being calibrated and filtered). This value may be different than the most recently-logged point, which is the value that appears on the plot and in general corresponds to an average of several ADC readings. Errors: attempting to set the value of an input channel, or of any channel when outputs are disabled, results in a “locked parameter” run-time error.

```text
Channel.Average
```

If statistics collection is enabled for the indicated channel (channel.Stats = on), this query returns the average over the most recent n A/D samples, where n is set with channel.Points.

```text
Channel.Current { Forward, Reverse, AC, off } (Temperature input channels only)
```

Selects the direction of the excitation current. In AC mode, the current direction is switched with each ADC reading and each measurement is the average of the two most recent readings, thereby eliminating errors caused by thermal EMFs. The excitation current can also be switched off entirely to control sensor self-heating; the sensor cannot be read while the excitation current is off.

```text
Channel.d/dt { On, Off } (Input channels only)
```

Enables or disables the derivative filter. If set to “On”, the value of the channel is replaced with its rate of change expressed in units such as degrees/second, Watts/second, etc. Since the derivative is normally somewhat noisy, the lowpass filter should be enabled when the derivative filter is used. Channels that have their derivative filter enabled can be used as inputs for PID feedback loops, in which case the feedback maintains a constant rate of temperature change rather than a constant absolute temperature. ChannelA.Diff "Channel B" (Input channels only) Enables or disables the difference filter. If channel B is valid, the value of channel A is replaced with the difference between channel A and channel B (e.g., A–B). If channel B does not exist, the difference feature is disabled and channel A’s output reverts to its normal value. Channel A must be an input. Examples:

```text
In1.diff(In 2)
```

Replaces the output of channel In 1 with the value (In 1 – In 2). Channel In 2 is unaffected.

```text
In1.diff()
```

Removes the differencing function from channel In 1. Channels that have their difference filter enabled can be used as the input for PID feedback loops, in which case the feedback maintains a constant temperature differential between two locations, rather than a constant absolute temperature. Errors: if channel A is not an input, a “not a valid instruction” error is produced at assembly time.

```text
Channel.Figures { 0, 1, 2, 3, 4, 5, 6, Default }
```

Sets the maximum number of figures that appear after the decimal point in the replies to remote queries of floating-point channel values, as well as on the front panel display. This setting does not affect how data is stored internally. If the Default option is selected, the number of figures is determined by the global

```text
System.Display.Figures setting.
```


<!-- PDF page 115 | manual page 103 -->

ChannelA.Follow "Channel B" (Virtual channels only) This instruction is only available for virtual channels (channels V1, V2, and V3) with an IO type of Input. If Channel B is a valid channel name, the value of the virtual channel is updated with the value of Channel B each time an ADC conversion occurs. To exit follow mode, issue the

```text
Channel.Follow() instruction with an empty argument.
```

```text
Channel.IOtype { Input, "Set out", "Meas out" } (Output channels only)
```

This instruction, which is only available for output channels, determines the channel’s direction. Not all options are available for every output channel. If the IO type is set to “Input”, the channel measures whatever value is present and does not produce an output; it becomes a high-impedance input. If the IO type is “Set out” or “Meas out”, the channel outputs either voltage, current, or power, depending on the Channel.Units setting. If “Set out” is selected, the CTC100 just displays whatever output was most recently requested by the PID feedback loop, remote interface, or front panel. If “Meas out” is selected, the displayed value is an ADC reading of the output. Errors: If a channel’s direction cannot be changed due to hardware limitations, attempting to set its IO type generates a run-time “locked parameter” error.

```text
Channel.Logging { Off, "0.1 s", "0.3 s", "3 s", "10 s", "30 s", "1 min",
```

"3 min", "10 min", "30 min", "1 hr", Default } Sets the log interval for this channel. “Default” makes this channel’s log interval the same as the global default interval (see the System.Log.Interval instruction). “Off” disables logging for this channel.

```text
Channel.Lopass { Off, "1 s", "3 s", "10 s", "30 s", "100 s", "300 s" }
```

(Input channels only) Sets the time constant for the lowpass filter. Input channels can be filtered with a 6th-order lowpass RC filter to remove noise. If enabled, the filter removes noise spikes and other transient signals that last for less than the selected time constant. The disadvantage is that the response speed of the sensor is also limited; that is, if your sensor can respond to temperature changes within 1 second and you select a 10 second lowpass filter, the sensor will now take 10 seconds to respond to temperature changes. Errors: attempting to use the

```text
Channel.Lopass instruction on an output channel results in a
```

compile-time “unrecognized instruction” error.

```text
Channel.LowLmt 0.0 (Output channels only)
```

```text
Channel.HiLmt 0.0 (Output channels only)
```

Constrains the minimum or maximum value of an output channel. These instructions can be used to prevent the PID loop, remote commands, or the front-panel controls from delivering excessive power to a heater. The limits must be specified in the same units that the output is expressed in. The limits must normally be set again when the output units are changed, since the limits are not converted to the new units. If the lower limit is greater than zero, it does not apply when the CTC100’s outputs are disabled with the “Output Enable” key or the OutputEnable off instruction. Errors: attempting to use one of these instructions on an input channel results in a compile-time “unrecognized instruction” error.

```text
Channel.Name "New channel name"
```

Changes the name of this channel. Once the name of a channel has been changed, the default channel name (In 1, In 2, Out 1, etc.) can no longer be used and all remote commands must address the channel by its new name.


<!-- PDF page 116 | manual page 104 -->

To determine the current names of the CTC100’s channels, use the getOutput.names instruction. Errors: If a macro changes a channel’s name, any attempts to address that channel again within the same macro will produce an “unrecognized instruction” error.

```text
Channel.Off (Output channels only)
```

Turns the selected channel off. The instruction cancels any active autotuning process, turns PID feedback off, and sets the channel’s output to zero or the channel’s lower limit (see the “channel.Low lmt” instruction), whichever is higher. Errors: attempting to use this instruction on an input channel results in a compile-time “unrecognized instruction” error.

```text
Channel.PCB 0.0 (Temperature input channels only)
```

Sets the maximum allowable temperature of the input circuit (e.g., the printed circuit board or PCB). If the temperature of the circuit exceeds this value and System.Other.Fan is Auto, the CTC100 increases the fan speed to cool the air inside the chassis. The PCB temperature is always expressed in °C, regardless of the System.Display.Units setting.

```text
Channel.Plot { 1, 2, 3, 4, 5, 6, 7, 8 }
```

Indicates which plot the channel should appear in when the Plot screen is showing and the Custom plot tab is selected. Plot 1 is the topmost plot. If no channels are assigned to a plot, that plot does not appear.

```text
Channel.Points 0
```

Controls the maximum number of ADC readings used to calculate the average and standard deviation. The value refers to the number of ADC readings, not the number of log points. Each time the number of points is changed, the accumulated statistics are cleared. Errors: if the number of points is not between 2 and 6000 inclusive, a run-time “parameter out of bounds” error occurs.

```text
Channel.Polarity { 0, 1 } (Digital I/O card relay channel only)
```

Sets the polarity of the relays. If both the polarity and the relay value are zero, the normally closed (NC) pins on the back panel are connected to the neighboring COM pins and the normally open (NO) pins are disconnected. If the polarity is 1, the reverse is true.

```text
Channel.Range { 10ê, 30ê, 100ê, 300ê, 1kê, 3kê, 10kê, 30kê, 100kê,
```

300kê, 2.5V, Auto } (Temperature input channels only) Sets the sensor measurement range. The default range is Auto. In general, a lower range results in a larger excitation current, less noise, and more accurate measurements. The CTC100 uses ASCII character 234 for the Ohms symbol. To type this character on a Windows computer, hold down the alt key and type 0234 on the number pad. On Windows computers the character appears as a letter “e” with a circumflex accent. Errors: If this command is used with a channel that is not a sensor input channel, a “not a valid instruction” error is produced.

```text
Channel.SD
```

If statistics collection is enabled for this channel (with channel.Stats), this instruction returns the standard deviation over the most recent points A/D samples.

```text
Channel.Selected { On, Off }
```

Controls whether or not a channel is selected. Selected channels are added to the current selection group and appear on the Numeric, Plot, and Channel screens. Examples:

```text
In1.selected(on)
```


<!-- PDF page 117 | manual page 105 -->

adds channel In 1 to the current selection group, if it hasn’t already been added.

```text
In1.selected = off
```

removes channel In 1 from the current selection group.

```text
Channel.Sensor { RTD, Thermistor, Diode, ROX } (Temperature input channels only)
```

Selects the sensor type for a channel. Select ROX for a ruthenium oxide sensor, Thermistor for other NTC resistive sensors, RTD for PTC resistive sensors, and Diode for cryogenic diode sensors. Some resistive cryogenic temperature sensors such as Rhodium-Iron, Germanium, and Carbon- Glass are not included in the list of available sensor types because they do not have standard calibration curves. To use these sensors, set the Sensor type to Thermistor or ROX and load a custom calibration table (see “Custom Calibration Tables” in the Introduction of this manual). Changing the sensor type may affect how the CTC hardware acquires data from the sensor. In particular, if the sensor type is changed from Thermistor to Diode, the CTC acquires voltage instead of resistance readings and a special high-accuracy excitation current source is used. Also, the RTD setting results in larger excitation currents than the other settings. The sensor type also affects which instructions are available in the channel.Cal menu. For example, if the sensor type is RTD, the channel.cal.type instruction offers a list of RTD types, and settings for the RTD’s Callender-van Duzen coefficients appear in the channel.cal submenu.

```text
Channel.Stats { on, off }
```

Using the remote interface, the average and standard deviation of the most recent n ADC readings can be continuously calculated, where n is defined using the channel.Points instruction. The values can be displayed on the graph screen using the System.Display.Stats instruction or queried with the channel.Average and channel.SD instructions.

```text
Channel.Stats turns sliding-window statistics collection on or off for a channel. When
```

statistics collection is turned on, the average and standard deviation over the most recent n ADC readings are calculated at each ADC conversion and can be displayed on the single or multiple plot screens or queried via the Average and SD instructions. n is the smaller of 1) the number of ADC readings acquired since statistics collection was enabled; 2) the number defined with the channel.Points instruction; or 3) the number of ADC readings acquired since the Points instruction was last issued. This command is only available through the remote interface.

```text
Channel.Units { W, A, V } (Heater output channels only)
```

By default, the outputs of the heater driver cards are measured in watts. Using the Units instruction, the output units of the output card can be changed to “A” (heater current) or “V” (heater voltage). Note that the low lmt and hi lmt settings are not automatically converted to the new units.

```text
Channel.Value 0.0
```

Identical to the Channel instruction. This command is only provided for consistency with the front-panel interface; the “.Value” is not necessary and can be omitted.

```text
Channel.alarm submenu
```

All channel.alarm instructions can only be applied to input channels. Issuing any of the following instructions for an output channel results in an assembly-time “unrecognized instruction” error.


<!-- PDF page 118 | manual page 106 -->

```text
Channel.alarm.lag 0
```

A non-zero lag prevents the alarm from triggering until the signal has continuously exceeded the alarm limits for the indicated number of seconds.

```text
Channel.alarm.latch { No, Yes }
```

Selecting No makes the channel’s alarm momentary; Yes makes the alarm latching. A momentary alarm only sounds while the input signal exceeds the alarm limits; a latching alarm, once triggered, continues to sound until the status or mode is set to off.

```text
Channel.alarm.min 0.0
```

```text
Channel.alarm.max 0.0
```

These instructions set the alarm thresholds. The alarm is triggered whenever the signal exceeds these values. The thresholds are specified in the same units in which the channel value is displayed. If the channel’s units are changed, the limits are not automatically updated.

```text
Channel.alarm.mask?
```

Returns a 32-bit integer that indicates which bit in the Alarm Status Register this alarm sets whenever it is tripped; for example, a mask value of 1 indicates that bit 0 is set; 2 indicates that bit

```text
1 is set; 4 indicates that bit 2 is set; and so on. The Alarm Status Register is part of the GPIB status
```

reporting system; see the IEEE488 commands section for more information. Errors: attempting to change the value of the mask produces a run-time “locked parameter” error.

```text
Channel.alarm.mode { Off, Level, Rate /s }
```

Enables or disables the alarm. The alarm can be programmed to trigger either when the level of the signal or its rate of change exceeds the thresholds. The rate of change is calculated over two successive A/D conversions and is therefore susceptible to noise; if necessary, use the channel’s lowpass filter to reduce noise.

```text
Channel.alarm.mute { True, False }
```

Turns off the alarm sound. Has no effect on the alarm relay. The alarm stays muted until the alarm condition disappears.

```text
Channel.alarm.output { channel name }
```

Associates an output channel with the alarm. This output is shut off whenever the alarm is triggered; that is, the output is set to zero and its feedback loop (if any) is disabled. Once the alarm status returns to “Off”, the output returns to its previous value and the feedback loop resumes if it was running to begin with. This feature can protect equipment from the excessive temperatures that can occur if a PID feedback loop is poorly tuned. To turn this feature off, issue the alarm.output command with an empty argument, i.e.:

```text
In1.alarm.output()
```

```text
Channel.alarm.relay { None, A, B, C, D }
```

An alarm can trigger one of the CTC100’s four relays. The alarm.relay instruction determines which, if any, of the four relays is triggered.

```text
Channel.alarm.sound { None, 1 beep, 2 beeps, 3 beeps, 4 beeps }
```

Controls which sound plays when the alarm goes off.

```text
Channel.cal submenu
```

All channel.cal instructions are only available for input channels.


<!-- PDF page 119 | manual page 107 -->

```text
Channel.cal.A
```

```text
Channel.cal.B
```

```text
Channel.cal.C
```

```text
Channel.cal.R0 0.0
```

These instructions set custom calibration coefficients for RTD, thermistor, or diode inputs with a custom calibration type. See the description of the A, B, C, and R0 buttons on page 65 for more information. Errors: If cal.Type is not set to Custom, attempting to set cal.A, cal.B, or cal.C produces a run-time “locked parameter” error. Attempting to use any of these instructions on a channel that is not a sensor input produces an assembly-time “unrecognized instruction” error.

```text
Channel.cal.Gain 0.0
```

```text
Channel.cal.Offset 0.0
```

These commands can be used to adjust a channel’s calibration. The offset and gain are applied after the sensor signal is converted to temperature. These instructions provide an easy way to make adjustments to a sensor’s calibration. Errors: Attempting to set the offset or gain on a channel that is not an input produces an assembly-time “unrecognized instruction” error.

```text
Channel.cal.Type { IEC751, US, Custom } (RTD sensor type)
```

```text
Channel.cal.Type { 100 ê, 300 ê, 1000 ê, 2252 ê, 3000 ê, 5000 ê, 6000 ê,
```

```text
10000 ê B, 10000 ê H, 30 kê, 100 kê, 300 kê, 1 Mê, Custom } (Thermistor
```

sensor type)

```text
Channel.cal.Type { DT-470, DT-670, Si410, Si415, Si430, Si435, Si440,
```

Si540, S700, S800, S900, S950, Custom } (Diode sensor type)

```text
Channel.cal.Type { RX-102A, RX-103A, RX-202A, RO600, R400, R500 } (ROX
```

sensor type)

```text
Channel.cal.Type { Custom, Standard } (Channels with custom calibration tables)
```

Determines which calibration curve is used for a particular channel. The available arguments depend on the value of the channel.Sensor setting. See the description of the Type button on page 64 for more information. The CTC100 uses ASCII character 234 for the Ohms symbol. To type this character on a Windows computer, hold down the alt key and type 0234 on the number pad. On Windows computers the character appears as a letter “e” with a circumflex accent.

```text
Channel.PID submenu
```

All channel.PID instructions can only be used on output channels. Attempting to use a PID instruction on an input channel results in a “not a valid instruction” error. By default, each PID loop has no assigned input channel. In this state, all PID settings are locked except for channel.PID.input. If a macro attempts to change the setpoint, the feedback gains, etc., a “locked setting” error is produced and the macro continues to run. An error message is only printed if Verbose is set to High.

```text
Channel.PID.D 0.0
```

```text
Channel.PID.I 0.0
```

```text
Channel.PID.P 0.0
```

These instructions set the PID gain factors. The PID equation is: Outputt = Pet + 0.5IT( (e0 + e1) + (e1 + e2) + … (et–2 + et–1) + (et–1 + et) ) + (D/T)(et – et–1) where P, I, and D are the derivative gains, et is the error (the difference between the setpoint and the PID input signal) at time t, and T is the ADC sampling time. Thus, larger values of P, I, or D


<!-- PDF page 120 | manual page 108 -->

produce a faster feedback response. Increasing P or I tends to create oscillations, while increasing D reduces oscillations but adds noise. Negative values of P, I, and D should be used if the output drives a fan or other device that cools the sample. Errors: Attempting to set P, I, or D when no PID input channel is selected produces a run-time “locked parameter” error. Attempting to set I or D when the PID mode is set to Follow also produces a run-time “locked parameter” error. Attempting to set P when the PID mode is set to Follow produces an assembly-time “Unrecognized instruction” error.

```text
Channel.PID.Ffwd "Channel name"
```

Selects a feedforward input channel. If a valid channel is selected and the PID mode is set to “on”, the value the value of the feedforward channel is added to the PID output at each ADC conversion. To disable this feature, issue the channel.ffwd() instruction with an empty argument. This feature can be used to implement feedforward control. The feedforward input should be some quantity with a known and predictable effect on the feedback system. The feedforward channel’s cal.offset and cal.gain controls can be used to scale the feedforward effect.

```text
Channel.PID.Gain 0.0
```

```text
Channel.PID.ZeroPt 0.0
```

These instructions set the offset and gain for Follow mode. They are only available when the PID mode of Channel is set to Follow. In Follow mode, the value of an output channel follows the value of another channel with offset and gain applied: Output = ( Input – Zero pt ) × Gain Note that “Input” can be either an input or an output channel. Also note that when the input is equal to the zero point, the output is zero. Errors: Issuing a zero point or gain instruction when the PID mode is set to On or Off produces an assembly-time “Unrecognized instruction” error.

```text
Channel.PID.Input "Channel name"
```

Determines which temperature the PID feedback loop controls. If the channel name does not exist, any previously-selected input is deselected, leaving no PID input selected and the PID feedback disabled.

```text
Channel.PID.Mode { Off, On, Follow }
```

Enables or disables PID feedback. Turning feedback off freezes the output at its current value but does not set the output to zero. Setting the mode to “On” starts PID feedback using the current PID gains. In “Follow” mode, the output is continuously set to the value of the channel selected with the input instruction, adjusted by the Zero pt and Gain factors. The input must be stable before either Step or Relay tuning is started. Furthermore, the output must be greater than half the step height before relay tuning is started. The best time to start a step response is when the system is first turned on at the beginning of the day, i.e. the heater is cold and its temperature stable. After the step response finishes, the feedback mode changes to manual and the heater ramps up to the setpoint. Once the temperature is stabilized at the setpoint, relay tuning can be used to produce more accurate PID parameters. When relay tuning is complete, the PID mode changes to manual. Errors: Attempting to set the PID mode when no PID input channel is selected produces a run- time “locked parameter” error.

```text
Channel.PID.Ramp 0.0
```

Ramp rate. Determines the setpoint ramp rate in degrees per second. If the ramp rate is nonzero, whenever the feedback setpoint is changed the feedback will gradually ramp the


<!-- PDF page 121 | manual page 109 -->

temperature to the new setpoint. If the ramp rate is set to zero, setpoint ramping is disabled and the CTC changes the temperature at the fastest possible rate. Errors: Attempting to set the ramp rate when no PID input channel is selected produces a run- time “locked parameter” error.

```text
Channel.PID.RampT 0.0
```

Ramp temperature. The ramp temperature is an internally-generated setpoint for the PID feedback loop; it is the temperature that the CTC100 is trying to maintain at the present moment. If the feedback is not running, the ramp temperature always equals the sensor temperature, since the CTC100 has no control over the sensor temperature when the feedback is not running. When the feedback is started, the ramp temperature automatically increases or decreases at the ramp rate until it reaches the setpoint. This feature allows you to bring your system up to its operating temperature at a controlled rate. The actual temperature of your experimental system should ideally follow the ramp temperature, perhaps lagging a few seconds behind, depending on how quickly your system responds and how well the PID parameters have been tuned. Once it reaches the setpoint, the ramp temperature remains at the setpoint as long as the feedback is running. If the setpoint is changed, the ramp temperature automatically increases or decreases at the ramp rate until it reaches the setpoint. If the feedback is disabled, the ramp temperature immediately begins to track the sensor temperature. To start a temperature ramp, enable the feedback, set the ramp rate, and then change

```text
Channel.PID.Setpoint to the desired end point of the ramp. In general, the ramp temperature
```

should not be directly set by the user, except perhaps as a way to cancel a ramp; for example,

```text
Out1.PID.RampT = #Out1.PID.setpoint
```

tells the CTC100 to stop gradually ramping the temperature and instead proceed as quickly as possible to the setpoint. On the other hand,

```text
Out1.PID.setpoint = #Out1.PID.RampT
```

stops ramping by freezing the temperature at its current value. The following line can be used to pause a macro until the ramp is complete:

```text
while (Out1.PID.RampT != Out1.PID.setpoint){ pause 1 s }
```

Errors: Attempting to set the ramp temperature when no PID input channel is selected produces a run-time “locked parameter” error.

```text
Channel.PID.Setpoint 0.0
```

Determines the PID setpoint. The PID loop attempts to keep the input at this value by changing the output. Errors: Attempting to set the setpoint when no PID input channel is selected produces a run- time “locked parameter” error. Issuing a setpoint instruction when the PID mode is set to Follow produces an assembly-time “Unrecognized instruction” error.

```text
Channel.PID.TMin 0.0
```

Each of the eight PID memory locations can be assigned a temperature range for zoned feedback. If zoned feedback is enabled by setting Channel.PID.Zone to Auto, any given memory location is automatically recalled whenever the PID input temperature enters its temperature range. The Channel.PID.TMin instruction determines that temperature range. It assigns a lower temperature bound to whichever memory location is currently selected. There is no TMax instruction; the upper end of the temperature range is the next-highest TMin value in the memory table.


<!-- PDF page 122 | manual page 110 -->

Errors: Attempting to set the minimum zone temperature when no PID input channel is selected produces a run-time “locked parameter” error.

```text
Channel.PID.Zone { 1, 2, 3, 4, 5, 6, 7, 8, Auto }
```

Sets the PID temperature zone. A set of PID gains, an input sensor, and a minimum temperature can be assigned to each of eight temperature zones. If the zone is set to Auto, a set of stored feedback parameters is automatically recalled whenever the ramp temperature (Channel.PID.RampT, which is usually the same as the feedback setpoint) enters one of the temperature zones. Any changes to P, I, D, or the input sensor are automatically reflected in the zone definition for the current zone. All eight PID zones can be viewed as a table on the front panel; see the description of the Zone button on page 66. If you don’t already know the feedback parameters to be loaded into the table, it’s usually easier to use the front panel rather than remote commands to determine the correct parameters and load them into the table. However, if the feedback parameters are already known, they can be loaded into the table with a macro such as the following:

```text
Out1.PID.Zone 1      ' select the first line of the table
```

'   and disable zoned feedback

```text
Out1.PID.Tmin 25     ' fill in the first line of the table…
```

```text
Out1.PID.P 1.5
```

```text
Out1.PID.I 0.13
```

```text
Out1.PID.D 0.04
```

```text
Out1.PID.Input In1
```

```text
Out1.PID.Zone 2      ' select the second line of the table
```

```text
Out1.PID.Tmin 35
```

```text
Out1.PID.P 0.75
```

```text
Out1.PID.I 0.05
```

```text
Out1.PID.D 0.03
```

```text
Out1.PID.Input In3
```

```text
Out1.PID.Zone 3      ' select the third line of the table
```

```text
Out1.PID.Tmin 1000   ' ensure that this line is never used
```

```text
Out1.PID.Zone Auto   ' enable zoned feedback
```

Errors: Attempting to change the zone when no PID input channel is selected produces a run- time “locked parameter” error.

```text
Channel.Tune submenu
```

See the “Automatic PID Tuning” section of this manual for more information on using these instructions.

```text
Channel.Tune.Lag 0.0
```

```text
Channel.Tune.StepY 0.0
```

These parameters provide the PID autotuners with initial guesses of the system’s response magnitude and time. Channel.Tune.StepY controls the height of the step response or relay disturbance, while Channel.Tune.Lag determines how long the tuner waits before it first evaluates the effect of the disturbance. If either value is too small, the autotuning algorithm will be susceptible to noise. The Y step size should be high enough to produce a temperature rise of several degrees, and the lag should be long enough for the temperature to rise noticeably. Errors: Attempting to set step Y or Lag when no PID input channel is selected results in a run- time “locked parameter” error.


<!-- PDF page 123 | manual page 111 -->

```text
Channel.Tune.Mode { Off, Auto, Step, Relay }
```

Starts or stops PID autotuning. Step starts the step response tuning algorithm; Relay starts the relay tuning algorithm. In Auto mode, the CTC100 begins a step response if the PID output is less than half of Channel.Tune.StepY; otherwise it begins the relay tuning procedure. Off cancels any PID autotuning that’s currently in progress.

```text
Channel.Tune.Type { Cons, Moderate, Aggr, Auto }
```

Determines how the PID tuner sets the feedback gains. Cons results in slow feedback response rates with little overshoot of the setpoint. Aggr results in fast response, but much more overshoot. Moderate produces intermediate results. Auto uses the conservative setting with the step response tuner and the aggressive setting with the relay tuner.

## Error codes

The CTC100 reports an error code if there’s an error in a macro and System.COM.Verbose is set to High. The error code appears in the error message sent to the communications port that initiated the macro, and is accompanied by an explanation of the error and which instruction caused the error. For example, if you send the word Hello to the CTC100 over the RS-232 port when System.COM.Verbose is set to High, the CTC100 replies with the following message: Error: "hello" is not a valid instruction (assembly error -113) -100 – -199: assembly errors Assembly errors are produced before the macro starts to run. If an assembly error is reported, the macro was cancelled before it began running. -102: Empty instruction. The instruction consisted of two quotes or parentheses in a row, with no text in between. -113: Invalid instruction. The instruction was not recognized. -109: Multiple argument error. Two or more arguments were expected, and the arguments provided did not conform to the types of arguments expected. -121: Numeric argument error. A numeric value was expected, but a non-numeric argument, or no argument, was provided. -158: List argument error. The argument must be chosen from a list of possible values, but the argument provided is not on the list. -180: Too many macros. The maximum number of macros (10 from any one I/O port or 50 from all sources combined) is already running. At least one macro must finish before any new macros can be started. -185: Excessive recursion. A macro may call another macro, which can call another macro, and so on, but only 6 levels of recursion are allowed. This error is always generated if a macro calls itself. -186: Assembled macro exceeds 4096 lines. When a macro is assembled, all of its subroutine calls are expanded into their component instructions (thus, the assembled macro only contains native instructions). The assembled macro cannot be longer than 4096 lines. -200 – -299: runtime errors Runtime errors are produced after the macro starts running. After a runtime error occurs, the macro continues to run. -221: Locked parameter. The parameter is locked (on the front panel, the control is greyed out) and cannot be changed.


<!-- PDF page 124 | manual page 112 -->

-222: Argument out of range. The argument was a numeric value and was too large or too small. -224: Bad argument. The argument must be chosen from a list of possible values, and the argument provided is not on the list. -225: Out of memory. At attempt was made to define a macro, but ten macros are already defined in RAM.

## Startup macros

To make a macro run automatically whenever the CTC100 boots up, enclose the macro in the following statement:

```text
define Startup(macro)
```

where macro is the text of the macro to be run. Send this line over a serial port or run it from a USB stick. The macro doesn’t run when the define statement is issued, but subsequently, it will

```text
run each time the CTC100 boots up. Note that the macro must be less than 1024 characters long
```

and must not call any macros stored on USB devices. For example, the following remote command defines a startup macro that displays a message each time the CTC boots up:

```text
define Startup(popup "Power has cycled")
```

If the Startup macro contains any errors, the macro won’t run and no error messages will appear. Therefore, it’s a good idea to test startup macros by running them normally, i.e. by sending the remote command Startup or using the Program screen to start the macro. Similar functionality can be obtained by saving a macro as a file called “autorun.txt” in the root directory (not the macros directory) of a USB device and keeping the device plugged in to the CTC100. This macro will automatically run each time the USB device is plugged into the CTC100 and each time the CTC100 is turned on with the USB device plugged in. Autorun macros are not limited to 1024 characters and can call other macros stored on the same USB device.


<!-- PDF page 125 | manual page 113 -->

## Sample macros

This section presents several sample macros to illustrate the capabilities of the CTC100. The macros are shown on multiple lines for clarity and can only be run as shown if they are input with a USB memory stick, as follows: 1. Enter the macro into a text editor such as Notepad. Save the macro as an ASCII text file with the extension “.txt”. Copy the file into a directory named “macros” on a USB memory stick or hard drive. 2. Plug the USB stick or drive into the CTC100. 3. Press the CTC100’s “System” key. A button with the macro’s file name should appear in the “Macros” column. Touch the button to start running the macro. The button remains highlighted as long as the macro is running. Touch the highlighted button to stop the macro. If the sample macros are sent to the CTC100 via the RS-232, GPIB, USB device, or Ethernet port, each macro must be formatted as a single line with the comments removed, otherwise each line will be treated as a separate macro, and the lines will all run at the same time instead of sequentially.

### Temperature profiles

The following macro ramps the temperature controlled by channel Out 1 to 100°C at a rate of 1°C/second. Once the ramp is complete, the system pauses for 1 minute at 100°C and then ramps the temperature down to 80°C. After another 1 minute pause, the system is allowed to cool back to room temperature by changing the feedback setpoint to 0 degrees (without ramping):

```text
Out1.PID.ramp = 1        ' set the ramp rate to 1 degree/s
```

```text
Out1.PID.setpoint = 100  ' start a ramp to 100 degrees
```

```text
waitForRamp              ' wait for the ramp to finish
```

pause 1 min              ' wait for 1 minute

```text
Out1.PID.setpoint = 80
```

```text
waitForRamp
```

pause 1 min

```text
Out1.PID.ramp = 0        ' disable ramping
```

```text
Out1.PID.setpoint = 0
```

The equals signs are optional and are shown for clarity. If this macro is entered from the “Program” screen, the “channel.” and “program.” prefixes must be included: channel.Out1.PID.ramp 1 channel.Out1.PID.setpoint 100

```text
program.waitForRamp
```

```text
program.pause 1 min
```

channel.Out1.PID.setpoint 80

```text
program.waitForRamp
```

```text
program.pause 1 min
```

channel.Out1.PID.ramp 0 channel.Out1.PID.setpoint 0 This is the easiest way to run a temperature profile, but it doesn’t work if two or more PID feedback loops are ramping at the same time. The problem is that waitForRamp actually waits for all setpoint ramps to end, whether or not they were started by the macro. A more elaborate version eliminates this issue by comparing the current value of the ramp (Out1.PID.rampT) with the endpoint of the ramp (Out1.PID.setpoint):


<!-- PDF page 126 | manual page 114 -->

```text
Out1.PID.ramp = 1
```

```text
Out1.PID.setpoint = 100
```

```text
while (Out1.PID.rampT!=Out1.PID.setpoint) { pause 1 s }
```

pause 1 min

```text
Out1.PID.setpoint = 80
```

```text
while (Out1.PID.rampT!=Out1.PID.setpoint) { pause 1 s }
```

pause 1 min

```text
Out1.PID.ramp = 0
```

```text
Out1.PID.setpoint = 0
```

A third option is to wait for the measured temperature to reach the endpoint of the ramp:

```text
Out1.PID.ramp = 1
```

```text
Out1.PID.setpoint = 100
```

```text
while (In1 < 99.5 || In1 > 100.5) { pause 1 s }
```

pause 1 min

```text
Out1.PID.setpoint = 80
```

```text
while (In1 > 80) { pause 1 s }
```

pause 1 min

```text
Out1.PID.ramp = 0
```

```text
Out1.PID.setpoint = 0
```

The pause 1 s instructions aren’t strictly necessary, but reduce the load on the CPU.

### Control a feedback setpoint with an analog input

The following macro controls the setpoint of channel Out 1 based on the voltage at analog input 1. The macro converts the ±10V analog voltage to a temperature between 0 and 100 degrees; another way to scale the analog voltage would be to use channel 5A’s offset and gain controls. The contents of the macro are placed in an infinite-repeat block (square brackets followed by a negative number). The waitforSample ensures that the block doesn’t run any more often than necessary (i.e., once per ADC sample).

```text
[
```

waitforSample

```text
if (Out1.PID.Mode==on) {
```

#x = #AIO1 #x+=10 #x*=5          ' note: spaces are not allowed before the ‘*’

```text
Out1.PID.setpoint = #x
```

} ]-1 The setpoint is only updated when the feedback is turned on. Although not necessary, this precaution keeps the macro from generating run-time errors when the setpoint is locked.

### Show channels with tripped alarms on the Numeric screen

This macro turns selection group 1 into a display of channels with tripped alarms. Once per second, if group 1 is selected, all channels whose alarm mode is “on” are selected; all other channels are deselected. The macro is best used with the Numeric screen visible, but also works with the Select or Plot screens.

```text
[
```

```text
if (group==1) { selectAlarmed }
```

pause 1 s ]-1


<!-- PDF page 127 | manual page 115 -->

### Show the PID setpoint in a virtual channel

Virtual input channels have a “follow” control that can be used to make the channel echo the value of any other channel. With a macro, the virtual channel can also be made to echo any CTC100 parameter — not just channel values. The following macro uses a virtual channel to echo a feedback setpoint. This macro makes it possible, for example, to graph the setpoint on the “Plot” screen alongside other variables, or (using the “Diff” button) to graph the difference between the setpoint and the actual temperature:

```text
[waitForSample  V1=#Out1.PID.rampT]-1
```

Each time an ADC conversion occurs, this macro sets channel V1 to the setpoint of channel “Out 1” (if the setpoint is ramping toward a given value, Out1.PID.rampT returns the current value of the ramp, while Out1.PID.setpoint returns the endpoint of the ramp). Because the macro is contained within a […]-1 statement it repeats indefinitely, running as a background task. Using the “diff” function of channel V1, the difference between the actual temperature and the feedback setpoint can be plotted. This can be helpful for monitoring the accuracy of setpoint ramps.

### Linearizing outputs when interfacing with external power supplies

If you need more heater power than the CTC100 can deliver, you can use the CTC100’s analog outputs to control a programmable power supply. Since the analog input on programmable power supplies usually sets the voltage or current supplied to the heater, the temperature rise of the heater roughly depends on the square of the CTC100’s output. For example, if a 1 V output increases the temperature by 1 degree over ambient, a 2 V output would increase the temperature by about 4 degrees. As a result, you may notice sluggish response at low output values and/or feedback oscillations at high outputs. Feedback performance can be made more consistent by linearizing the PID output vs. temperature response curve. One way to linearize the PID output is to apply a custom calibration table to the output channel (see page 24 for a description of how to make and upload calibration tables). In this case, the calibration table is a file containing comma-separated data in the format “X1, Y1, X2, Y2, …”, where Xn is the analog output, in volts, to be produced when the PID algorithm requests output Yn. To produce such a table experimentally, set the analog output to a series of different voltages. At each analog IO voltage Xn, measure the temperature Yn at which the system stabilizes. Another way to linearize the PID output is by using a macro to apply a simple equation to the PID output. Use a virtual channel such as channel V1 to host the PID feedback loop. Set the IO type of channel V1 to “Meas out”, then configure channel V1’s PID loop with the appropriate input sensor and temperature setpoint. Set the IO type of analog I/O channel A to “Set out” or “Meas out” and disable channel AIO A’s PID feedback loop. Next, run the following macro, which sets AIO A to the square root of channel V1 each time an ADC conversion occurs.

```text
[
```

```text
waitForSample
```

#x = #V1 #x^=0.5 AIOA = #x ]-1

### Control instrument functions with the digital IO lines

This macro enables the feedback for channel “Out 1” whenever bit 0 of the digital I/O is high, and disables the feedback whenever the bit is low. The program runs indefinitely.


<!-- PDF page 128 | manual page 116 -->

' start with the feedback turned off

```text
Out1.PID.mode = off
```

' this loop repeats indefinitely

```text
while (1) {
```

' wait for DIO bit 0 to go high, then turn feedback on

```text
while (DIO & 0x01 = 0) { pause 0.25 s }
```

```text
Out1.PID.mode = manual
```

' wait for DIO bit 0 to go low, then turn feedback off

```text
while (DIO & 0x01 = 1) { pause 0.25 s }
```

```text
Out1.PID.mode = off
```

} The next macro lets DIO bit 1 control which temperature sensor serves as the input for channel Out 1’s feedback loop:

```text
[
```

#x = DIO #x &= 2

' if bit 1 is clear and the PID input channel is not In 1, ' set the PID input channel to In 1

```text
if (#x==0 && Out1.PID.input!=$In 1) { Out1.PID.input=(In 1) }
```

' if bit 1 is set and the PID input channel is not In 2, ' set the PID input channel to In 2

```text
if (#x==2 && Out1.PID.input!=$In 2) { Out1.PID.input=(In 2) }
```

pause 0.25 s ]-1 Within an if or while statement, the “$” prefix prevents the following text from being treated as a query. If the $ prefix were left out, the statement would attempt to compare the name of the PID input channel to the value of channel In 1, rather than to the string “In 1”.

### Drive a solid state relay with the digital IO lines

In some high-power applications, the current to a heating or cooling unit is provided by an external power supply and modulated with an external solid state relay (SSR). To modulate the heater or cooler power and obtain accurate temperature control, a variable duty cycle square wave, similar to pulse width modulation but typically with a cycle time of several seconds, is required from the CTC100. For example, to supply half of the maximum power to the heater, the CTC100 would need to turn the relay on for 5 seconds, off for 5 seconds, on for 5 seconds, etc. The following procedure transforms the output of a PID feedback loop into a variable duty cycle square wave that can be output on the CTC100’s digital IO lines and used to drive a solid state relay. The macro works well as long as a period of about 10 seconds or longer and a resolution of 0.1 seconds is acceptable. If a much shorter period or greater resolution is needed, it would be better to fabricate an external analog-to-PWM circuit and drive it with an analog I/O channel. First, make channel V1 the feedback output, and make it produce a value between 0 and 100. To do this, select channel V1 and set the following parameters:

• Low lmt: 0
• Hi lmt: 100
• IO type: Meas out
• PID input: select the temperature channel to be controlled
• PID mode: set to "off" for now

<!-- PDF page 129 | manual page 117 -->

• PID setpoint: set to the desired temperature
Next, select channel DIO and set the following parameters:

• IO type: set out
• PID input: should be blank; or, the PID mode should be off.
Now run the following macro by sending it over a serial port (in which case it all has to be on one line) or by copying it onto a USB stick (save it as a .txt file in a directory named “macros”):

```text
[
```

```text
waitForSample
```

#d = 0

```text
if (#V1>#t) { #d = 1 }
```

```text
DIO = #d
```

#t += 1

```text
if (#t>100) { #t = 0 }
```

]-1 To test the macro, set V1's value to 50 and plot channel DIO. You should see a square wave with a duty cycle of 50% and a period of 10 seconds: high for 5 seconds, low for 5 seconds, high for 5 seconds, etc. Reduce V1 to 25 and the duty cycle should go to 25%. Before the feedback can be used, the PID gain factors will need to be set by using the automatic tuning feature on channel V1. If tuning is successful, the feedback should now operate normally. If more than one feedback loop is required, set up channels V2 and/or V3 as described for channel V1, and add these lines after the { #d = 1 } statement:

```text
if (#V2>#t) { #d+=2 }
```

```text
if (#V3>#t) { #d+=4 }
```

The macro can automatically run every time the CTC100 is turned on; just send the command “define Startup (…)”, replacing the … with the macro contents.
