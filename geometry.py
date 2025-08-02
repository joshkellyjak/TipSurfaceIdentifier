# ===============================================================
# File:            geometry.py
# Project:         Blade Tip Surface Identification
# Description:     Common geometry utilities
#
# Author:          Joshua A. Kelly
# Insititution:    Univeristy of Liverpool
# Date Created:    01/08/2025 (DD/MM/YYYY)
# Python Version:  3.10.13
#
# Dependencies:    numpy
#
# Notes:
#   - identifyPointsWithinRadius is a candidate for optimisation
#     however unless the mesh is huge the cost of this is not
#     too crazy
#
# ===============================================================

import numpy as np
from core.progressBar import ProgressBar

def identifyPointsWithinRadius(shroud_point_data, blade_point_data, eps):
    """
        Identifies all points on the blade surface that are sufficiently
        close to the shroud
    """
    total_calcs = len(shroud_point_data) * len(blade_point_data)
    tip_points = list()
    registered_index = list()
    progress = ProgressBar(total=total_calcs)
    i = 0

    for shroud_pt in shroud_point_data:
        for blade_pt in blade_point_data:
            i+=1
            progress.update(i)
            # Prevent registering duplicate points
            if getDistanceBetweenTwoPoints(shroud_pt, blade_pt) < eps and blade_pt.index not in registered_index:
                tip_points.append(blade_pt)
                registered_index.append(blade_pt.index)
    
    return tip_points

def getDistanceBetweenTwoPoints(point_shroud, point_blade):
    dist = (point_shroud.x - point_blade.x)**2
    dist += (point_shroud.y - point_blade.y)**2
    dist += (point_shroud.z - point_blade.z)**2
    return np.sqrt(dist)

def checkCandidateRadii(tip_points):
    # Compute radial distances (in XY plane)
    radii = np.linalg.norm(tip_points[:, :2], axis=1)  # sqrt(x^2 + y^2)

    # Check statistics
    r_min = np.min(radii)
    r_max = np.max(radii)
    r_mean = np.mean(radii)
    r_std = np.std(radii)

    # Define a tolerance threshold (adjust based on your blade size)
    tolerance = 1e-5  # e.g. 0.001 units

    # Check if all within tolerance
    if r_max - r_min <= tolerance:
        print(f"All tip candidates lie on a consistent radius within ±{tolerance}.")
    else:
        print(f"Tip candidate radii vary: min={r_min:.6f}, max={r_max:.6f}, range={r_max - r_min:.6f}")
        print(f"Standard deviation of radius: {r_std:.6f}")