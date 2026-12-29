import os
home = os.environ.get("HOME")
xdgcache = os.environ.get("XDG_CACHE_HOME",
    os.path.join(home,".cache")
)

cacheDir = os.path.join(xdgcache,"mcpk")
os.makedirs(cacheDir,exist_ok=True)
gradleDir = os.path.join(cacheDir,"gradle")
os.makedirs(gradleDir,exist_ok=True)
buildCache = os.path.join(cacheDir,"build")
os.makedirs(buildCache,exist_ok=True)

xdgdata = os.environ.get("XDG_DATA_HOME",
    os.path.join(home,".local","share")
)

dataDir = os.path.join(xdgdata,"mcpk")
os.makedirs(dataDir,exist_ok=True)
repoDir = os.path.join(dataDir,"repos")
os.makedirs(repoDir,exist_ok=True)
repos = os.path.join(dataDir,"repos.toml")
config = os.path.join(dataDir,"config.toml")