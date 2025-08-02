# ===============================================================
# File:            point.py
# Project:         Blade Tip Surface Identification
# Description:     Point class
#
# Author:          Joshua A. Kelly
# Insititution:    Univeristy of Liverpool
# Date Created:    01/08/2025 (DD/MM/YYYY)
# Python Version:  3.10.13
#
# Dependencies:    numpy
#
# ===============================================================

import numpy as np

class Point:
    def __init__(self, _index, _x, _y, _z):
        self.index = _index
        self.x = _x
        self.y = _y
        self.z = _z
        self.r = np.sqrt(self.x**2 + self.y**2)
        self.theta = np.arctan2(self.y, self.x)
        pass

    def getRadialDistance(self):
        # Gets radial distance from origin
        return self.r

def getCoords(points):
    return np.array([[p.x, p.y, p.z] for p in points])

def getCylindricalCoords(points):
    return np.array([[p.r, p.theta, p.z] for p in points])