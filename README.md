# Submachine-Legacy-AP v0.2.0
Archipelago implementation for Submachine Legacy  
The game internally use notation referencing the old flash game names for each of the chapters, thus, most of the APWorld code does too  
s1-s10 refers to Chapters 1-10  
s0 refers to "Ruin" (Formerly Submachine 0)  
sf refers to "Future" (Formerly Submachine Future Loop Foundation)  
s32 refers to "Sand" (Formerly Submachine 32 Chambers)  
sn refers to "Priority Assignment: Shattered Quadrant" (Formerly Submachine Network)  

# Setup
You can make a separate directory for the AP version of the game if you like  
The directory can be anywhere, but must contain the data.win file and submachine.exe, which you can copy from your steam installation  
You also need the vault folder, as it contains all of the game's assets  
The steam files are not required, and steam integration has been removed  
You will need to include three files from this github into the installation directory: gm-apclientpp.dll, item_id.csv, and location_id.csv  
Lastly, you will need to patch the data.win file with the appropriate patch for the method you prefer, either xdelta or bs_patch  

# Connecting to the game
Upon startup, the game will ask you to load or create a profile  
Each profile has it's own save directory, and can be deleted here too  
After selecting a profile, you can then enter your AP credentials  
Once you connect, you will be shown the connection status in one final menu  
Once you click "enter", you cannot change your profile without first closing the game (To be changed later)  

# Randomization
The following chapters are currently implemented:  
s0, s1, s2, s4  
Every inventory item you can pick up is a check, with those same inventory items being your items you can receive  

# Conclusion
This is just a very early version at the moment, much more will be developed in the following weeks/months  

Special Thanks LeonarthCG for making the gamemaker netcode to make implementations like this one possible
