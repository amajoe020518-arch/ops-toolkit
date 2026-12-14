import subprocess
import yaml

def load_settings(path):
  with open(path) as f:
    return yaml.load(f, Loader=yaml.Loader)

def backup(folder):
  subpreocess.call("tar -czf backup.tgz " + folder, shell=True)
