from stl import mesh
import sys
import numpy as np

# --- Settings ---
input_file = 'cone.stl'
output_file = 'cone_shifted.stl'
z_shift = 50.0

# --- Load STL ---
m = mesh.Mesh.from_file(input_file)

# --- Shift Z values ---
m.vectors[:, :, 2] += z_shift

# --- Save new STL ---
m.save(output_file)
print(f"Saved shifted STL to: {output_file}")
