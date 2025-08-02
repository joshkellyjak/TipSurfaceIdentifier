# ===============================================================
# File:            geometry.py
# Project:         Blade Tip Surface Identification
# Description:     Plotting utilities
#
# Author:          Joshua A. Kelly
# Insititution:    Univeristy of Liverpool
# Date Created:    01/08/2025 (DD/MM/YYYY)
# Python Version:  3.10.13
#
# Dependencies:    numpy, matplotlib
#
# ===============================================================

import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np


def plotTipCandidates(blade_coords, tip_points, shroud_coords=None, ax=None):
    """
    Plots the 3D blade surface with overlaid tip surface candidate points.
    """
    if ax is None:
        fig = plt.figure()
        ax = fig.add_subplot(projection='3d')

    ax.scatter(blade_coords[:, 0], blade_coords[:, 1], blade_coords[:, 2],
               s=5, color='lightgray', label='Blade surface coordinates')

    ax.scatter(tip_points[:, 0], tip_points[:, 1], tip_points[:, 2],
               s=10, color='red', label='Tip surface candidates')

    ax.set_xlabel('X (radial)')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Tip Surface Classification via PCA Normals')
    ax.legend()

    if shroud_coords is not None:
        ax.set_xlim(min(blade_coords[:, 0]), max(shroud_coords[:, 0]))
        ax.set_ylim(min(shroud_coords[:, 1]), max(shroud_coords[:, 1]))
        ax.set_zlim(min(shroud_coords[:, 2]), max(shroud_coords[:, 2]))

    return ax


def plotHistograms(alignments, flatness_values, alignment_threshold=0.9, flatness_threshold=0.05):
    """
    Plots two histograms: one for normal–radial alignment and one for flatness.
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Histogram of alignment
    axes[0].hist(alignments, bins=50, color='skyblue', edgecolor='k')
    axes[0].set_title("Histogram of Normal–Radial Alignment")
    axes[0].set_xlabel("Dot product (alignment)")
    axes[0].set_ylabel("Frequency")
    axes[0].axvline(alignment_threshold, color='red', linestyle='--', label='Threshold')
    axes[0].legend()

    # Histogram of flatness
    axes[1].hist(flatness_values, bins=50, color='lightgreen', edgecolor='k')
    axes[1].set_title("Histogram of Flatness (s[2]/s[0])")
    axes[1].set_xlabel("Flatness")
    axes[1].set_ylabel("Frequency")
    axes[1].axvline(flatness_threshold, color='red', linestyle='--', label='Threshold')
    axes[1].legend()

    plt.tight_layout()
    return fig, axes


def plotFullGeometry(blade_coords, shroud_coords, tip_coords):
    """
    Plots the full blade geometry, shroud, and tip region in separate 3D views.
    """
    fig1 = plt.figure()
    ax1 = fig1.add_subplot(projection='3d')
    ax1.scatter(blade_coords[:, 0], blade_coords[:, 1], blade_coords[:, 2], s=2)
    ax1.scatter(shroud_coords[:, 0], shroud_coords[:, 1], shroud_coords[:, 2], s=2)
    ax1.set_title("Blade and Shroud")

    fig2 = plt.figure()
    ax2 = fig2.add_subplot(projection='3d')
    ax2.scatter(tip_coords[:, 0], tip_coords[:, 1], tip_coords[:, 2], s=2, color='red')
    ax2.set_xlim(min(blade_coords[:, 0]), max(shroud_coords[:, 0]))
    ax2.set_ylim(min(shroud_coords[:, 1]), max(shroud_coords[:, 1]))
    ax2.set_zlim(min(shroud_coords[:, 2]), max(shroud_coords[:, 2]))
    ax2.set_title("Tip Region")

def plotMeridionalBlade(blade_cyl_coords):
    """
    Plots the blade in the meridional plane
    """
    fig = plt.figure()
    ax = fig.add_subplot()

    ax.scatter(blade_cyl_coords[:,0], blade_cyl_coords[:,2])
    plt.show()
