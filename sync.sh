#! /bin/sh
files=".aider.conf.yml .envrc .gitignore .python-version bot.py install.sh model.py requirements.txt sync.sh utils.py"

for file in $files; do
  scp "$file" "$AGENT_HOST:$AGENT_PATH/$file"
done