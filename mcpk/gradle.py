import os,subprocess,shutil
from . import data
from .debug import *
gradlepath = None

class GradleError(Exception):
    pass

def make_exist() -> str:
    global gradlepath
    if shutil.which("gradle"):
        gradlepath = os.path.join(data.gradleDir,"gradlew")
        gradlebuild = os.path.join(data.gradleDir,"build.gradle")
        if not os.path.exists(gradlebuild): # HACK: gradle: hey wtf theres no project
            open(gradlebuild,"w").close() # me: yeah but there's a build.gradle so shut up
        if not os.path.exists(gradlepath):
            subprocess.check_call(["gradle","wrapper"],cwd=data.gradleDir) # gradle: oh ok you right bro
    else:
        raise GradleError("Gradle is not installed. Please install gradle with your system package manager.")
    return gradlepath

def check_version():
    try:
        out:str = subprocess.check_output([gradlepath,"--version"],text=True)
        lns = out.split("\n")
        idx = lns.index("------------------------------------------------------------")
        idx += 1
        ver = lns[idx]
        _,_,ver = ver.rpartition(" ")
        info(f"Using gradle version {ver}!")
        return ver
    except subprocess.CalledProcessError as e:
        raise GradleError("Failed to check version",e)
    except (ValueError,IndexError) as e:
        raise GradleError("Unsupported gradle version! (--version format differs from what is expected)",e)

def run_task(task,gradle:str=None):
    if gradle == None: gradle = gradlepath
    subprocess.run([gradle,task])