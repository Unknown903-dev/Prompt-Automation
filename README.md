# Prompt-Automation 

## Repository Traffic

![Repository Traffic](./docs/traffic.svg?v=3e9235657e6f)

## Setups

- [Codex setup](docs/codex-setup.md)
- [Claude setup](docs/claude-setup.md)

note: this repo is only for mac users, window users is not currently supported, if youd like to spend the time and add the ability for windows fill free to use my automated functions in [repo email-automation-scripts](https://github.com/Unknown903-dev/email-automation-scripts/blob/main-2.0/send-email-by-cursor/canvas_email_invitations.py)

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
