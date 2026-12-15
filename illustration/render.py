"""Rebuild all raster plates from the project root."""

from drawing import render
from horizon import view
from larder import larder
from paper import paper
from plate import plate

if __name__ == '__main__':
    paper()
    plate()
    render()
    view()
    larder()
