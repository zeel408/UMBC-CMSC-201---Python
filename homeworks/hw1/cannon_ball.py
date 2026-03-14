"""
file: cannon_ball.py
author: zeel Patel
date: 9/15/23
section:44
email: zeelp1@umbc.edu
description: calculation distance
"""
import math
g = 9.8
ini_velocity=float(input("enter the initial velocity (V0): "))
theta_degrees=float(input("enter the angle in degrees that you will fire in the cannon: "))

theta_radi= theta_degrees * (math.pi/180)
distance=(ini_velocity**2 * math.sin(2 * theta_radi)) /g
print(f"the distance the cannon ball will travel is {distance} meters")
