codex_prompt = "you are currently in a loop with codex, codex can see your entire response tell me what you think, if theres any issue give codex a prompt to fix the issue if theres no issue give me the next prompt to continue, if you have any questions and unsure just do what you reccomend and ill try to resolve it later remind me when i ask for a summary "

# 60sec x 5 = 300sec = 5min
codex_desktop_response_time = 300

##########################################

#for codex and claude
project = "/Users/YOUR-NAME/Prompt-Automation"

###########################################
#for claude only
prompt = "/Users/YOUR-NAME/Prompt-Automation/prompt.txt"

# 60sec x 5 = 300sec = 5min
claude_desktop_response_time = 300

claudes_prompt = ("Heres a reminder this chat is part of a loop with Claude Code. "
                 "Each message that arrives here from Claude Code"
                 " is a turn in that loop. For each one, write your"
                 f" reply into {prompt}, overwriting what's there, and"
                 " don't reply in this chat. Claude Code reads that"
                 " file and sends its next message back here. Don't run"
                 " any scripts, including claude/claude-run.py and claude/continue-claude.py"

                #fill free to edit the last string everything else keep it the same
                "great now back to the project tell me what you think, if theres any issue give claude code a prompt to fix the issue if theres no issue give me the next prompt to continue, if you have any questions and unsure just do what you reccomend and ill try to resolve it later remind me when i ask for a summary later"
)
