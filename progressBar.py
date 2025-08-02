# ===============================================================
# File:            progressBar.py
# Project:         Blade Tip Surface Identification
# Description:     Progress bar class
#
# Author:          Joshua A. Kelly
# Insititution:    Univeristy of Liverpool
# Date Created:    01/08/2025 (DD/MM/YYYY)
# Python Version:  3.10.13
#
# Dependencies:    sys, numpy
#
# ===============================================================

import sys
import numpy as np

class ProgressBar:
    def __init__(self, total, length=40, update_step=0.1):
        self.total = total
        self.length = length
        self.update_step = update_step
        self.last_percent_shown = -1

    def update(self, iteration):
        percent = 100 * iteration / self.total
        if (percent - self.last_percent_shown) >= self.update_step or iteration == self.total:
            self.last_percent_shown = percent
            filled_length = int(self.length * iteration // self.total)
            bar = '█' * filled_length + '-' * (self.length - filled_length)
            sys.stdout.write(f'\rProgress: |{bar}| {percent:.1f}% ({iteration}/{self.total})')
            sys.stdout.flush()
            if iteration == self.total:
                print() 
    
def getCoords(points):
    return np.array([[p.x, p.y, p.z] for p in points])

def getCylindricalCoords(points):
    return np.array([[p.r, p.theta, p.z] for p in points])

def getCoordsWithIndex(points):
    return np.array([[p.index, p.x, p.y, p.z] for p in points])