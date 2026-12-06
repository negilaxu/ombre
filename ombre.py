from art import Artwork
import os

print('Generating Images')

os.makedirs('test', exist_ok=True)

for i in range(1, 11):
  filepath = os.path.join('test', f'test-{i}.png')

  grain = i * 0.1

  art = Artwork(grain_level=grain)
  art.save_to_file(filepath)
