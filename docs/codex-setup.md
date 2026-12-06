## what you need to do first:

- your vs code must be on left screen and your ai desktop application on right use the move and resize feature on the top left green, hover over it and select.
- check your ai desktop and see if folder has been collapsed look at `/assets` folder for an example on how it should look, if it is collapsed and no longer showing all the folders replace the `collapse_project.txt` text from `False` to `True`
- have 3 terminal opens the terminals must be split terminals, meaning i should be able to see all 3 terminals at the same time. you can do this by opening a terminal and you should see a icon that looks like a book or a square with a line in the middle.
- if your on codex we need copy hook.json and move it to correct directory do this by running `python3 hooks.py` and go to your chatgpt desktop application -> profile -> settings -> hooks -> accept the hooks config
- if your on codex and you want to use this project you must head over to `run_file.txt` and replace the `False` text with `True`.  This will allow run.py to run everytime codex finishes and responds. if you dont want this to run everytime a codex session ends you must put False.