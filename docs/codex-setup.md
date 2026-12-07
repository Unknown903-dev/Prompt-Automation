## what you need to do first:

you need claude desktop so download it here 
https://chatgpt.com/download/

1. your vs code must be on left screen and your ai desktop application on right use the move and resize feature on the top left green, hover over it and select.

2. check your ai desktop and see if folder has been collapsed look at [`/assets`](../assets/) folder for an example on how it should look, if it is collapsed and no longer showing all the folders replace the [`collapse_project.txt`](../collapse_project.txt) text from `False` to `True`

   <img src="../assets/codex-project.png" alt="Codex project" width="240">

3. have 3 terminal opens

   - the terminals must be split terminals, meaning i should be able to see all 3 terminals at the same time.
   - you can do this by opening a terminal and you should see a icon that looks like a book or a square with a line in the middle.
   - with left terminal you can run the [`python3 -m codex.codex-run`](../codex/codex-run.py), i reccomend not using it at all, unless testing.
   - the middle terminal do nothing, commands will be executed there.
   - the right terminal, run codex you do this by typing `codex`, if theres an update either skip it or update it.

4. we need to copy [hook.json](../codex/hooks.json) and move it to correct directory

   - do this by running [`python3 -m codex.hooks`](../codex/hooks.py)
   - you must replace YOUR-NAME with your correct directory name
   - and go to your `chatgpt desktop application -> profile -> settings -> hooks -> accept the hooks config`

5. you want to use this project you must head over to [`run_file.txt`](../run_file.txt) and replace the `False` text with `True`.

   - This will allow [codex-run.py](../codex/codex-run.py) to run everytime codex finishes and responds.
   - if you dont want this to run everytime a codex session ends you must put False.

6. last thing you must do is define the directory you are working on

   - head over to [`config.py`](../config.py)
   - and replace this `/Users/your_name/your-project-directory` with your directory of your project
   - fill free to adjust and double check the config is correct

7. now to take it for test drive you must give codex cli a prompt first once your done and make sure the flow works perfectly.

    - you can even just say hi just to test it
    - note: codex will need full access if you intend to not monitor it, or give it a list of commands you allow it to execute. it may ask for permission to read the current repo allow it
