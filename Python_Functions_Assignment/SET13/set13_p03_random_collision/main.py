# Final fixed version of the name-collision task.
#
# During the exercise, a local file named random.py can shadow Python's standard
# random module. Then `import random` may load the local file, and
# `random.randint(...)` can fail because the local file does not define randint.
# The fix is to remove/rename the local random.py and delete __pycache__.

import random

print("Fixed import - random.randint:", random.randint(1, 10))
