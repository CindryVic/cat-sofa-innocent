import os
import shutil

# The one image: a cat wearing complete innocence beside the sofa it
# definitely, absolutely, never touched. The cushion tells another story.
here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "cat.png"), "/output/entry.png")
