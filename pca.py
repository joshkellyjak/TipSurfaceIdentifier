# ===============================================================
# File:            pca.py
# Project:         Blade Tip Surface Identification
# Description:     PCA calculation methods
#
# Author:          Joshua A. Kelly
# Insititution:    Univeristy of Liverpool
# Date Created:    01/08/2025 (DD/MM/YYYY)
# Python Version:  3.10.13
#
# Dependencies:    numpy, scipy
#
# ===============================================================

import numpy as np
from scipy.spatial import KDTree
from core.point import getCoords

class PCA:
    def __init__(self, tip_points):
        self.tip_points = tip_points
        self.tip_coords = getCoords(tip_points)
        self.tip_tree = KDTree(self.tip_coords, leafsize=10)
        pass
    
    def determineTipCandidates(self, alignment_threshold, flatness_threshold):

        tip_candidates = list()
        normals = list()
        alignments = list()
        flatness_values = list()

        for i, point in enumerate(self.tip_coords):
            dists, indxs = self.tip_tree.query(point, k=25)
            neighbours = [self.tip_points[indx] for indx in indxs]
            normal, flatness = self.estimateNormalPCA(getCoords(neighbours))
            
            radial_dir = self.radialUnitVector(point)
            flatness_values.append(flatness)
            if np.dot(normal, radial_dir) < 0:
                normal = -normal
            normals.append(normal)

            alignment = np.dot(normal, radial_dir)
            alignments.append(alignment)
            if abs(alignment) >= alignment_threshold and flatness < flatness_threshold:
                tip_candidates.append(i)

        normals = np.array(normals)

        return self.tip_coords[tip_candidates], normals, alignments, flatness_values

    def estimateNormalPCA(self, neighbours):
        centroid = np.mean(neighbours, axis=0)
        centered = neighbours - centroid
        u, s, vh = np.linalg.svd(centered)
        normal = vh[2]
        flatness = s[2]/s[0] if s[0] > 1e-8 else 0
        return normal, flatness

    def radialUnitVector(self, p):
        x, y, _ = p
        norm = np.sqrt(x*x + y*y)
        return np.array([x, y, 0]) / norm if norm > 1e-6 else np.array([0, 0, 0])