"""
Unified Full Video: Linear Dependence & Linear Independence
Topic: Linear Algebra and Calculus (M3)
Duration: ~4 minutes 40 seconds
Visual-Only Educational Animation (3Blue1Brown Style)
"""

from manim import *
import sys
import os
sys.path.append(os.path.dirname(__file__))

from scene1_intro import Scene1Intro
from scene2_linear_combinations import Scene2LinearCombinations
from scene3_linear_dependence import Scene3LinearDependence
from scene4_linear_independence import Scene4LinearIndependence
from scene5_worked_example import Scene5WorkedExample
from scene6_summary_credits import Scene6SummaryCredits

class FullVideo(Scene):
    def construct(self):
        # Scene 1: Introduction and Hook
        Scene1Intro.construct(self)
        
        # Scene 2: Linear Combinations
        Scene2LinearCombinations.construct(self)
        
        # Scene 3: Linear Dependence
        Scene3LinearDependence.construct(self)
        
        # Scene 4: Linear Independence
        Scene4LinearIndependence.construct(self)
        
        # Scene 5: Mathematical Worked Example
        Scene5WorkedExample.construct(self)
        
        # Scene 6: Final Comparison, Summary & Credits
        Scene6SummaryCredits.construct(self)
