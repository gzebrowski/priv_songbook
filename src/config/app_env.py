import os
import sys

from pathlib import Path

import environ

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
testing_mode = "test" in sys.argv or "pytest" in sys.argv

env_file = BASE_DIR / '../.env'
if testing_mode and os.path.isfile(BASE_DIR / '../.env_test'):
    env_file = BASE_DIR / '../.env_test'

env = environ.Env(
    # set casting, default value
    DEBUG=(bool, False),
    CLICKJACKING_ENABLED=(bool, True),
    OPENAI_API_KEY=(str, ""),
)
environ.Env.read_env(env_file)
