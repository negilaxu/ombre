from art import Artwork
from blocks import BlocksArtwork
from circles import CirclesArtwork
from lines import LinesArtwork
import os

print('Generating Images')

os.makedirs('generated_art', exist_ok=True)

for i in range(1, 11):
  filepath = os.path.join('generated_art', f'grad-{i}.png')

  art = Artwork()
  art.save_to_file(filepath)

for i in range(1, 11):
  filepath = os.path.join('generated_art', f'blocks-{i}.png')

  art = BlocksArtwork()
  art.save_to_file(filepath)

for i in range(1, 11):
  filepath = os.path.join('generated_art', f'circles-{i}.png')

  art = CirclesArtwork()
  art.save_to_file(filepath)

for i in range(1, 11):
  filepath = os.path.join('generated_art', f'lines-{i}.png')

  art = LinesArtwork()
  art.save_to_file(filepath)
