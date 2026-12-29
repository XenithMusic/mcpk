import tomllib
from . import data

try:
    with open(data.config,"rb") as f:
        config = tomllib.load(f)
except FileNotFoundError as e:
    config = {}

def declareDefault(key,default):
    if not key in config:
        config[key] = default

declareDefault("preferPrebuilt",False)

def get(key):
    return config[key]