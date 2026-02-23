import shutil
import subprocess
import os
import warnings


def has_command(name: str, check_version_flag=True) -> bool:
    if shutil.which(name) is None:
        return False
    if check_version_flag:
        try:
            subprocess.run(
                [name, "--version"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=True,
            )
        except Exception:
            return False
    return True

# if the os is windows, check for nmake and cl 
use_scikit_build_core = False
if os.name != "nt":
    if has_command("g++") or has_command("clang++"):
        use_scikit_build_core = True

if use_scikit_build_core:
    from scikit_build_core.build import *
else:
    if os.name == "nt":
        warnings.warn("Windows C++ extension building is not supported yet.")
    else:
        warnings.warn("Neither g++ nor clang++ found. C++ extensions will not be built. If you wish to use the faster C++ extension, please install g++ or clang++ and ensure they are in your PATH.")
    from setuptools.build_meta import *


