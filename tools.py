import subprocess
import yaml

def load_settings(path):
  with open(path) as f:
    return yaml.safe_load(f)

def backup(folder):
  subpreocess.call(["tar -czf backup.tgz ", folder], check=True)
