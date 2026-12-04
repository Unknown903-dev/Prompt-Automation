put this in ~/.codex/hooks.json
This tells codex what script to run when done
once you did this head over to codex cli and run /hooks and approve the changes

the hook allows a command, originally i was going to have it write a status with true or false but its ineffecient. we can just have it run the script directly,so no while loop needed.

{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python3 /Users/name/Prompt-Automation/runs.py"
          }
        ]
      }
    ]
  }
}
