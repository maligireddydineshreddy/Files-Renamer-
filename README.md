
RENAMING PROJECT

CONDITIONS

1) It works by sorting screenshots in alphabetical order and rename it.
2) Symbols like ( / and : ) are removed.
3) If the name like >255 letters, rename will skipped for respected  
   screenshot.
4) Renamed folder is created in Parent library of the given file.

How to install python in mac ?

1) check whether you have installed before

   python --version

2) if it returns something like this Python 3.13.x ,you are good to go.
3)Else,type (single line at a time)

   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   brew install python
   python3 --version
4)It shows the installed version.

PORCESS:

1) save the ( renamer.py ) file on desktop.
2) open terminal. Type these commands
    
   2.1) cd ~/Desktop/
   2.2) python3 -m venv env
   2.3) source env/bin/activate
   2.4) pip install openpyxl
   2.5) python renamer.py

3) Browse excel file and screenshot folder.
4) Enter the start and end row inputs.
5) Recheck before using the the generated files.
