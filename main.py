# Entry point: publish the bundled cat image as the submission output.
import os
import shutil

# The one image: a cat wearing complete innocence beside the sofa it
# definitely, absolutely, never touched. The cushion tells another story.
here = os.path.dirname(os.path.abspath(__file__))
# Ensure the output directory exists before copying the image into it.
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "cat.png"), "/output/entry.png")
