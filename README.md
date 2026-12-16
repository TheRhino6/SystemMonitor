# SystemMonitor

Description:

Monitors your system's CPU, Motherboard and GPU, giving you a visual overlay that tracks usage and temperature.

Current build compatibility:

Currently the build only works on Linux on a PopOS architecture. Does not currently work on an ARM architecture.

Installation instructions:

To start, download the package from GitHub. Go into your file system and find where your system downloads to. Enter the folder "SystemMonitor" and scroll down to "SystemMonitor-linux-x86_64.tar.gz". Right click and press "Extract All". Extract to a folder of your convenience. Once complete, go to the folder you extracted the files to. You should see a folder named "SystemMonitor-linux-x86_64". Enter the folder and click on "SystemMonitor" and it will run.

Features:

The program will automatically scan your pc and detect your build. It will then give you the current usage and temperatures of parts every second. The current values will change colour depending how close to cirtical and slowdown temperatures your PC is running at. It also keeps track of peak values for the session and the average values over the last 1000 readings.

Colours:

Black = Normal
Yellow = Warning/close to slowdown limits
Red = Close to critical/shutdown values
Grey = Can't detect
Blue = Error