# Prompt-Automation


## what you need to do first
- your vs code must be on left screen and your ai desktop application on right use the move and resize feature on the top left green, hover over it and select.
- check your ai desktop and see if folder has been collapsed look at `/assets` folder for an example on how it should look, if it is collapsed and no longer showing all the folders replace the `collapse_project.txt` text from `False` to `True`
- have 3 terminal opens the terminals must be split terminals, meaning i should be able to see all 3 terminals at the same time. you can do this by opening a terminal and you should see a icon that looks like a book or a square with a line in the middle.

# if your on codex
- if your on codex we need copy hook.json and move it to correct directory do this by running `python3 hooks.py` and go to your chatgpt desktop application -> profile -> settings -> hooks -> accept the hooks config
- if your on codex and you want to use this project you must head over to `run_file.txt` and replace the `False` text with `True`.  This will allow run.py to run everytime codex finishes and responds. if you dont want this to run everytime a codex session ends you must put False. 


## The workflow

codex -> staged changes -> put the git diff in a file and copy prompt from your agent -> go to desktop ai for example chatgpt and use chat mode -> give the ai the agents prompt and git diff -> copy the entire chat from desktop ai and send to codex we're assuming the chat is giving you a prompt and the architecual design.

Then when you come back to your project you can review, test, and understand the changes by reading chat history / code.

## Problem:
I need a way to loop my prompts with no human in the loop with the most simplest and less complicated way, with out having to buy api credits or anything like that.
I should be able to go to work while my ai continues the project. Then I can check what the ai does after work.

## Solution:

The initial Plan

Stage all files with command
Generate file of staged files with command

Automate Go to ai desktop application (for example like chatgpt) the chat should be already opened to the proper folder you want

Automate click plus button for file 
Automate upload file 
Send prompt or file of prompt, and the file of staged commits, and type 
commit the changes and tell me what you think if theres an issue give me a prompt to fix the issue if there no issue give me the next prompt to continue.

Then sleep for 10 minutes
Automate scroll till you hit the button maybe have a timer or a long enough loop

Copy entire chat

Automate go back to vs code 
Automate paste ctrl v the chat to codex

Sleep for 25 min

Then continue loop 


Note: instead of clicking directly on the app for vs code or the chosen ai desktop application we can go to Apps type name and it will reappear where we left off.


## Is this efficient:
hell no, but it works and its less complicated.
Its not a fancy ai workflow, but it gets the job done.