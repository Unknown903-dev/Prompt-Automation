## what you need to do first:

you need claude desktop so download it here 
https://claude.com/download

1. your vs code must be on left screen and your ai desktop application on right use the move and resize feature on the top left green, hover over it and select.

2. check your ai desktop and see if folder has been collapsed look at [`/assets`](../assets/) folder for an example on how it should look, if it is collapsed and no longer showing all the folders replace the [`collapse_project.txt`](../collapse_project.txt) text from `False` to `True`

   <img src="../assets/claude-project.png" alt="Claude project" width="240">

3. have 3 terminal opens

   - the terminals must be split terminals, meaning i should be able to see all 3 terminals at the same time.
   - you can do this by opening a terminal and you should see a icon that looks like a book or a square with a line in the middle.
   - with left terminal the automated script will soon run [`python3 -m claude.continue-claude`](../claude/continue-claude.py), so do nothing there make sure you are in Prompt-Automation directory.
   - the middle terminal do nothing, commands will be executed there just make sure you are in Prompt-Automation directory.
   - the right terminal, run claude you do this by first going to your project directory not prompt-automation then you type `claude`, if theres an update either skip it or update it.

4. we need to copy [settings.json](../claude/settings.json) and move it to correct directory

   - do this by running [`python3 -m claude.settings`](../claude/settings.py)
   - you must head over to [claude/settings.json](../claude/settings.json) and replace YOUR-NAME with your correct directory name
   -  you shouldnt have to approve anything you can type `/hooks` in claude cli to check

5. you want to use this project you must head over to [`run_file.txt`](../run_file.txt) and replace the `False` text with `True`.

   - This will allow [claude-run.py](../claude/claude-run.py) to run everytime claude finishes and responds.
   - if you dont want this to run everytime a claude session ends you must put False.

6. last thing you must do is define the directory you are working on

   - head over to [`config.py`](../config.py)
   - and replace this `/Users/your_name/your-project-directory` with your directory of your project
   - double check everything in [config.py](../config.py) and make sure it is accurate

7. now to take it for test drive you must give claude cli a prompt first once your done and make sure the flow works perfectly.

    - you can even just say hi just to test it
    - note: claude will need full access if you intend to not monitor it give it a list of commands it is allowed to execute.it may ask for permission to read the current repo allow it. 
